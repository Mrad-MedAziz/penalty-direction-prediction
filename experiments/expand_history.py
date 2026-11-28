"""Run the fixed historical-coverage extension; never replace pilot outputs."""
import gzip
import hashlib
import json
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import pandas as pd
import requests

from run_pilot import add_columns
from src.evaluation import add_previous_penalties, comparison_table, evaluate_predictions

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/expanded_history'
OUT = ROOT / 'data/processed/expanded_history'
START, END = '2018-01-01', '2022-11-19'
SOURCE_COMMIT = '4b73468fc5b0f1950f9f66fada70ad3a4f9327cb'


def get_json(url):
    for attempt in range(3):
        try:
            response = requests.get(url, timeout=90)
            response.raise_for_status()
            return response.json()
        except requests.RequestException:
            if attempt == 2:
                raise
            time.sleep(attempt + 1)


def source_json(commit, relative):
    path = RAW / (relative + '.gz')
    if path.exists():
        with gzip.open(path, 'rt') as handle:
            return json.load(handle)
    data = get_json(f'https://raw.githubusercontent.com/statsbomb/open-data/{commit}/data/{relative}')
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, 'wt') as handle:
        json.dump(data, handle)
    return data


def penalties_from_events(events, metadata):
    rows = []
    for event in events:
        if event.get('type', {}).get('name') != 'Shot':
            continue
        shot = event.get('shot', {})
        if shot.get('type', {}).get('name') != 'Penalty':
            continue
        rows.append({
            **metadata, 'id': event['id'], 'index': event['index'],
            'period': event['period'], 'player': event.get('player', {}).get('name'),
            'player_id': event.get('player', {}).get('id'),
            'team': event.get('team', {}).get('name'), 'location': event.get('location'),
            'shot_end_location': shot.get('end_location'),
            'shot_outcome': shot.get('outcome', {}).get('name'),
            'shot_body_part': shot.get('body_part', {}).get('name'),
            'shot_technique': shot.get('technique', {}).get('name'),
            'duration': event.get('duration'),
        })
    return rows


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    pilot_path = ROOT / 'data/processed/penalties.csv'
    pilot_digest = hashlib.sha256(pilot_path.read_bytes()).hexdigest()
    pilot = pd.read_csv(pilot_path)
    target_ids = set(pilot.player_id.dropna().astype(int))
    source_path = RAW / 'source.json'
    if source_path.exists():
        commit = json.loads(source_path.read_text())['commit']
        if commit != SOURCE_COMMIT:
            raise ValueError('Cached source revision differs from the published protocol')
    else:
        commit = SOURCE_COMMIT
        source_path.write_text(json.dumps({'commit': commit, 'start': START, 'end': END}, indent=2))
    print(f'Source commit: {commit}; fixed window {START} to {END}', flush=True)
    competitions = source_json(commit, 'competitions.json')
    catalog = {}
    errors = []
    seasons = [c for c in competitions if c['competition_gender'] == 'male']
    # Read all male season match lists; date filtering does not assume season naming.
    def season_matches(c):
        return c, source_json(commit, f"matches/{c['competition_id']}/{c['season_id']}.json")
    with ThreadPoolExecutor(max_workers=6) as pool:
        futures = [pool.submit(season_matches, c) for c in seasons]
        for future in as_completed(futures):
            c, matches = future.result()
            for match in matches:
                if START <= match['match_date'] <= END:
                    mid = match['match_id']
                    catalog[mid] = {
                        'match_id': mid, 'match_date': match['match_date'],
                        'kick_off': match['kick_off'], 'competition_id': c['competition_id'],
                        'season_id': c['season_id'], 'competition_name': c['competition_name'],
                        'season_name': c['season_name'],
                    }
    print(f'Historical candidate matches: {len(catalog)}', flush=True)
    manifest = []
    def roster(mid):
        teams = source_json(commit, f'lineups/{mid}.json')
        ids = {p['player_id'] for team in teams for p in team['lineup']}
        return mid, sorted(ids & target_ids)
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = {pool.submit(roster, mid): mid for mid in catalog}
        for n, future in enumerate(as_completed(futures), 1):
            mid = futures[future]
            try:
                _, overlap = future.result()
                manifest.append({**catalog[mid], 'target_player_ids': json.dumps(overlap),
                                 'selected': bool(overlap), 'status': 'lineup_checked'})
            except Exception as error:
                errors.append({'stage': 'lineup', 'match_id': mid, 'error': str(error)})
            if n % 100 == 0:
                print(f'Lineups checked: {n}/{len(catalog)}', flush=True)
    pd.DataFrame(manifest).to_csv(OUT / 'match_coverage.csv', index=False)
    selected = [row for row in manifest if row['selected']]
    print(f'Matches with target takers in lineups: {len(selected)}', flush=True)
    rows = []
    def extract(row):
        mid = row['match_id']
        events = source_json(commit, f'events/{mid}.json')
        return mid, penalties_from_events(events, catalog[mid])
    with ThreadPoolExecutor(max_workers=6) as pool:
        futures = {pool.submit(extract, row): row['match_id'] for row in selected}
        for n, future in enumerate(as_completed(futures), 1):
            mid = futures[future]
            try:
                _, extracted = future.result()
                rows.extend(extracted)
                for row in manifest:
                    if row['match_id'] == mid:
                        row['status'] = 'events_checked'
            except Exception as error:
                errors.append({'stage': 'events', 'match_id': mid, 'error': str(error)})
            if n % 25 == 0:
                print(f'Events checked: {n}/{len(selected)}; penalties: {len(rows)}', flush=True)
    pd.DataFrame(manifest).sort_values(['match_date', 'kick_off']).to_csv(OUT / 'match_coverage.csv', index=False)
    (OUT / 'errors.json').write_text(json.dumps(errors, indent=2))
    if not rows:
        raise RuntimeError('No historical penalties retrieved; no evaluation produced')
    historical = pd.DataFrame(rows).drop_duplicates('id').sort_values(['match_date', 'kick_off', 'match_id', 'index'])
    add_columns(historical)
    historical.to_csv(OUT / 'historical_penalties.csv', index=False)
    historical['sample'] = 'history'
    pilot['sample'] = 'world_cup_2022'
    combined = pd.concat([historical, pilot], ignore_index=True).drop_duplicates('id')
    combined = combined.sort_values(['match_date', 'kick_off', 'match_id', 'index'], kind='stable').reset_index(drop=True)
    predictions = add_previous_penalties(combined)
    target = predictions[predictions['sample'] == 'world_cup_2022'].copy()
    assert len(target) == len(pilot)
    target.to_csv(OUT / 'world_cup_predictions.csv', index=False)
    comparison_table(target).to_csv(OUT / 'comparison.csv', index=False)
    original = pd.read_csv(ROOT / 'data/processed/comparison.csv')
    paired = target[target.id.isin(set(original.id))]
    comparison_table(paired).to_csv(OUT / 'original_pilot_rows.csv', index=False)
    eligible = historical[historical.direction.isin(['Left', 'Center', 'Right']) & historical.player_id.notna()]
    coverage = pilot[['player_id', 'player']].drop_duplicates('player_id').copy()
    coverage['historical_eligible_penalties'] = coverage.player_id.map(eligible.groupby('player_id').size()).fillna(0).astype(int)
    coverage.to_csv(OUT / 'player_coverage.csv', index=False)
    results = {
        'source_commit': commit, 'history_window': [START, END],
        'historical_candidate_matches': len(catalog), 'selected_matches': len(selected),
        'retrieval_errors': len(errors), 'historical_penalties': len(historical),
        'historical_eligible_penalties': len(eligible), 'target_takers': len(coverage),
        'target_takers_with_prior_coverage': int((coverage.historical_eligible_penalties > 0).sum()),
        'expanded_returning_takers': evaluate_predictions(target),
        'original_pilot_rows': evaluate_predictions(paired),
        'pilot_file_sha256': pilot_digest,
    }
    assert hashlib.sha256(pilot_path.read_bytes()).hexdigest() == pilot_digest
    (OUT / 'results.json').write_text(json.dumps(results, indent=2))
    print(json.dumps(results, indent=2), flush=True)


if __name__ == '__main__':
    main()
