"""Download all in-scope men's matches from the pinned official source.

Event-level inputs stay local under reports/v2/inputs because source terms
restrict redistribution. No v1 file is overwritten.
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from datetime import date
from collections import Counter
import gzip
import hashlib
import json
import math
import subprocess
import threading
import time
import requests
import pandas as pd

from .config import ROOT, OUT, REVISION, START, END
from src.geometry import estimate_direction, classify_direction

_thread = threading.local()
CACHE = OUT / '.cache/source'
INPUT = OUT / 'inputs'
LEGACY = ROOT / 'data/raw/expanded_history'


def _get(relative):
    path = CACHE / (relative + '.gz')
    if path.exists():
        content = gzip.decompress(path.read_bytes())
        origin = 'v2_cache'
    elif (LEGACY / (relative + '.gz')).exists() and json.loads((LEGACY/'source.json').read_text())['commit'] == REVISION:
        content = gzip.decompress((LEGACY/(relative+'.gz')).read_bytes())
        origin = 'v1_cache_at_same_revision_reencoded_json'
    else:
        if not hasattr(_thread, 'session'):
            _thread.session = requests.Session()
        for attempt in range(3):
            try:
                response = _thread.session.get(f'https://raw.githubusercontent.com/statsbomb/open-data/{REVISION}/data/{relative}', timeout=90)
                response.raise_for_status()
                content = response.content
                break
            except requests.RequestException:
                if attempt == 2:
                    raise
                time.sleep(attempt + 1)
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_suffix('.tmp')
        temporary.write_bytes(gzip.compress(content))
        temporary.replace(path)
        origin = 'official_source_download'
    return json.loads(content), {'relative': relative, 'sha256': hashlib.sha256(content).hexdigest(), 'origin': origin}


def _parallel(items, function, workers=8):
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(function, item): item for item in items}
        for future in as_completed(futures):
            yield futures[future], future.result()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    INPUT.mkdir(exist_ok=True)
    tracked = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode().split('\0')
    originals = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in tracked if name.endswith('.csv') and not name.startswith('reports/v2/')}
    assert len(originals) == 19
    (OUT/'v1_csv_hashes.json').write_text(json.dumps(originals, indent=2))
    (INPUT/'source_revision.json').write_text(json.dumps({'revision': REVISION, 'window': [START, END]}, indent=2))
    licence_response = requests.get(f'https://raw.githubusercontent.com/statsbomb/open-data/{REVISION}/LICENSE.pdf', timeout=60)
    licence_response.raise_for_status()
    (INPUT/'StatsBomb_User_Agreement.pdf').write_bytes(licence_response.content)
    licence_digest = hashlib.sha256(licence_response.content).hexdigest()
    source, record = _get('competitions.json')
    manifest = [record]
    seasons = [c for c in source if c.get('competition_gender') == 'male']
    catalog, outside, bad_dates = {}, 0, 0
    print('Inventorying all listed male competition/seasons at', REVISION, flush=True)
    for competition, (matches, record) in _parallel(seasons, lambda c: _get(f"matches/{c['competition_id']}/{c['season_id']}.json")):
        manifest.append(record)
        for match in matches:
            day = match.get('match_date')
            try:
                date.fromisoformat(day)
            except (TypeError, ValueError):
                bad_dates += 1
                continue
            if not START <= day <= END:
                outside += 1
                continue
            item = {'match_id': match['match_id'], 'match_date': day, 'kick_off': match.get('kick_off'),
                    'competition_id': competition['competition_id'], 'competition_name': competition['competition_name'],
                    'season_id': competition['season_id'], 'season_name': competition['season_name']}
            if item['match_id'] in catalog:
                assert catalog[item['match_id']] == item, ('conflicting_match_metadata', item['match_id'])
            catalog[item['match_id']] = item
    print('In-scope matches to inspect:', len(catalog), flush=True)
    rows, match_inventory, errors = [], [], []
    def events(item):
        return _get(f"events/{item['match_id']}.json")
    try:
        for n, (metadata, (events_data, record)) in enumerate(_parallel(list(catalog.values()), events), 1):
            manifest.append(record)
            found = 0
            for event in events_data:
                if event.get('type', {}).get('name') != 'Shot' or event.get('shot', {}).get('type', {}).get('name') != 'Penalty':
                    continue
                found += 1
                shot = event['shot']
                location, endpoint = event.get('location'), shot.get('end_location')
                try:
                    y = estimate_direction(location, endpoint)
                except (TypeError, ValueError):
                    y = None
                label = classify_direction(y, 38.95, 41.05)
                player_id = event.get('player', {}).get('id')
                missing = (not event.get('id') or player_id is None or event.get('index') is None or not metadata['kick_off'])
                reason = 'missing_required_fields' if missing else ('invalid_or_nonforward_coordinates' if label is None else ('Out' if label == 'Out' else 'eligible'))
                rows.append({**metadata, 'id': event.get('id'), 'index': event.get('index'), 'period': event.get('period'),
                             'player_id': player_id, 'player': event.get('player', {}).get('name'),
                             'location': json.dumps(location), 'shot_end_location': json.dumps(endpoint),
                             'shot_outcome': shot.get('outcome', {}).get('name'), 'y_goal': y, 'direction': label,
                             'exclusion_reason': reason, 'valid_fields': not missing and y is not None})
            match_inventory.append({**metadata, 'penalties': found, 'status': 'events_checked'})
            if n % 100 == 0 or n == len(catalog):
                print(f'Matches checked: {n}/{len(catalog)}; penalties extracted: {len(rows)}', flush=True)
    except Exception as error:
        errors.append({'error': type(error).__name__ + ': ' + str(error)})
        (OUT/'retrieval_errors.json').write_text(json.dumps(errors, indent=2))
        raise
    frame = pd.DataFrame(rows)
    known = frame.id.notna()
    assert frame.loc[known, 'id'].is_unique, 'Duplicate penalty event IDs'
    frame = frame.sort_values(['match_date', 'kick_off', 'match_id', 'index', 'id'], kind='stable').reset_index(drop=True)
    frame.to_csv(INPUT/'penalties.csv', index=False)
    pd.DataFrame(match_inventory).sort_values(['match_date', 'match_id']).to_csv(INPUT/'matches.csv', index=False)
    (INPUT/'source_manifest.json').write_text(json.dumps(manifest, indent=2))
    scope = {'revision': REVISION, 'start': START, 'end': END, 'gender': 'male', 'matches': len(catalog),
             'penalties': len(frame), 'players_all_nonmissing': int(frame.player_id.nunique()),
             'competitions': int(frame.competition_id.nunique()), 'seasons_with_matches': len(set((m['competition_id'],m['season_id']) for m in catalog.values())),
             'excluded_reasons': frame.exclusion_reason.value_counts().to_dict(), 'labelled_out_including_other_missing_fields': int(frame.direction.eq('Out').sum()),
             'missing_date_match_entries': bad_dates, 'outside_window_match_entries': outside,
             'retrieval_errors': [], 'inputs_csv_sha256': hashlib.sha256((INPUT/'penalties.csv').read_bytes()).hexdigest(),
             'licence': {'name': 'StatsBomb Public Data User Agreement', 'url': f'https://github.com/statsbomb/open-data/blob/{REVISION}/LICENSE.pdf',
                         'research_and_public_analysis': 'permitted under source terms', 'sha256': licence_digest,
                         'event_level_redistribution': 'restricted by sections 1.2.1 and 7; inputs and predictions kept local',
                         'existing_v1_redistribution_permission': 'TODO: author confirmation; original files unchanged'},
             'other_providers': 'Not included: no other-provider licence and coordinate harmonisation audit completed.'}
    (OUT/'source_summary.json').write_text(json.dumps(scope, indent=2))
    (INPUT/'source_metadata.json').write_text(json.dumps(scope, indent=2))
    inventory = pd.DataFrame(match_inventory).groupby(['competition_id','competition_name','season_id','season_name'],dropna=False).agg(matches=('match_id','size'),penalties=('penalties','sum')).reset_index()
    inventory.to_csv(OUT/'competition_seasons.csv', index=False)
    print(json.dumps(scope, indent=2), flush=True)


if __name__ == '__main__':
    main()
