"""Verify final historical evidence and preserve source/annotation integrity."""
from pathlib import Path
import argparse
import ast
import hashlib
import json
import pandas as pd

from src.evaluation import add_previous_penalties, comparison_table, evaluate_predictions
from src.geometry import estimate_direction, classify_direction

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / 'reports'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--skip-media-audit', action='store_true',
                        help='Reproduce published CSV results without private local media')
    parser.add_argument('--output-dir', type=Path, default=REPORTS,
                        help='Where to write regenerated summary files')
    args = parser.parse_args()
    report_dir = args.output_dir
    report_dir.mkdir(parents=True, exist_ok=True)
    protected = json.loads((REPORTS / 'protected_files_before_cleanup.json').read_text())
    verified_count = 0
    if not args.skip_media_audit:
        for record in protected:
            path = ROOT / record['path']
            if not path.is_file():
                raise SystemExit(f'Missing local media: {path.relative_to(ROOT)}. '
                                 'For the public checkout, use --skip-media-audit.')
            assert hashlib.sha256(path.read_bytes()).hexdigest() == record['sha256'], path
            verified_count += 1

    pilot = pd.read_csv(ROOT / 'data/processed/penalties.csv')
    assert len(pilot) == 64 and pilot.id.is_unique
    for _, row in pilot.iterrows():
        y = estimate_direction(ast.literal_eval(row.location), ast.literal_eval(row.shot_end_location))
        assert pd.isna(row.y_goal) if y is None else abs(row.y_goal-y) < 1e-8
        label = classify_direction(y, 38.95, 41.05)
        assert pd.isna(row.direction) if label is None else label == row.direction
    pilot = add_previous_penalties(pilot)
    p = evaluate_predictions(pilot)
    assert p['baseline_one_prediction']['correct'] == 7
    assert p['baseline_two_prediction']['correct'] == 6
    assert all(r['total'] == 13 for r in p.values())

    historical = pd.read_csv(ROOT / 'data/processed/expanded_history/historical_penalties.csv')
    assert len(historical) == 158 and historical.id.is_unique
    assert historical.match_date.between('2018-01-01', '2022-11-19').all()
    assert set(historical.id).isdisjoint(pilot.id)
    historical['sample'] = 'history'
    pilot['sample'] = 'target'
    combined = pd.concat([historical, pilot], ignore_index=True).sort_values(
        ['match_date', 'kick_off', 'match_id', 'index'], kind='stable'
    ).reset_index(drop=True)
    target = add_previous_penalties(combined)
    target = target[target['sample'] == 'target']
    e = evaluate_predictions(target)
    assert e['baseline_one_prediction']['correct'] == 14
    assert e['baseline_two_prediction']['correct'] == 12
    assert all(r['total'] == 21 for r in e.values())
    saved = pd.read_csv(ROOT / 'data/processed/expanded_history/comparison.csv')
    regenerated = comparison_table(target).set_index('id').loc[saved.id]
    for column in ('direction', 'baseline_one_prediction', 'baseline_two_prediction'):
        assert regenerated[column].tolist() == saved[column].tolist()
    original_ids = set(pd.read_csv(ROOT / 'data/processed/comparison.csv').id)
    paired = evaluate_predictions(target[target.id.isin(original_ids)])
    assert all(r['correct'] == 8 and r['total'] == 13 for r in paired.values())

    rows = []
    for cohort, values in [('pilot_13', p), ('enriched_same_13', paired), ('enriched_21', e)]:
        for method, result in values.items():
            rows.append({'experiment': 'historical', 'cohort': cohort, 'method': method,
                         **result, 'status': 'reproduced_descriptive',
                         'interpretation': 'Small selective sample; no general superiority claim'})
    for experiment, path in [('body_cues', 'body_cue_comparison/summary.csv'),
                             ('decision_tree', 'decision_tree/summary.csv')]:
        table = pd.read_csv(ROOT / 'data/processed' / path)
        if 'delay_frames' in table:
            table = table[table.delay_frames == 3]
        for _, row in table.iterrows():
            method = row.get('model', str(row.get('family', '')) + ':' + str(row.get('cue_group', '')))
            rows.append({'experiment': experiment, 'cohort': 'original_pose_33', 'method': method,
                         'correct': int(row.correct), 'total': int(row.total),
                         'accuracy_percent': float(row.accuracy_percent),
                         'status': 'PROVISIONAL_SOURCE_POSE_AUDIT_FAILED',
                         'interpretation': 'Includes wrong/unverifiable poses; not validated taker-cue evidence'})
    pd.DataFrame(rows).to_csv(report_dir / 'resultats_finaux.csv', index=False)
    status = [
        ('historical_pilot', 'closed_reproduced', '64 penalties; paired comparison on 13'),
        ('historical_extension', 'closed_reproduced', '158 historical penalties; comparison on 21'),
        ('centre_sensitivity', 'closed_descriptive', 'Same 21 event IDs; no optimal boundary selected'),
        ('pose_models', 'closed_provisional', '4 quality exclusions proposed; no new 29-case scores produced'),
        ('manual_foot_measurements', 'closed_exploratory', 'Image-plane examples only; no validated prediction accuracy'),
        ('toe_orientation_and_ball_distance', 'not_completed', 'Insufficient verified landmarks across dataset'),
    ]
    pd.DataFrame(status, columns=['experiment', 'status', 'scope']).to_csv(
        report_dir / 'etat_des_experiences.csv', index=False)
    summary = {'protected_files_verified': verified_count,
               'media_audit': 'skipped' if args.skip_media_audit else 'passed', 'pilot_rows': 64,
               'pilot_accuracy': p, 'enriched_accuracy': e, 'paired_13_enriched': paired,
               'pose_results': 'provisional; quality audit failed; not validated',
               'closure_date': '2026-11-28'}
    (report_dir / 'verification.json').write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
