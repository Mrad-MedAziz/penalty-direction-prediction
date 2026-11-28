"""Run fixed centre-zone sensitivity checks from cached processed data."""
from pathlib import Path
import pandas as pd

from src.evaluation import add_previous_penalties, comparison_table, evaluate_predictions
from src.geometry import classify_direction

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'data/processed/expanded_history'
OUT = SOURCE / 'sensitivity'
ZONES = [('narrow', 39.30, 40.70), ('original', 38.95, 41.05), ('wide', 38.60, 41.40)]


def main():
    OUT.mkdir(exist_ok=True)
    historical = pd.read_csv(SOURCE / 'historical_penalties.csv')
    target = pd.read_csv(SOURCE / 'world_cup_predictions.csv')
    historical['sample'] = 'history'
    target['sample'] = 'world_cup_2022'
    combined = pd.concat([historical, target], ignore_index=True)
    assert combined.id.is_unique
    combined = combined.sort_values(
        ['match_date', 'kick_off', 'match_id', 'index'], kind='stable'
    ).reset_index(drop=True)
    primary = pd.read_csv(SOURCE / 'comparison.csv')
    primary_ids = set(primary.id)
    summaries = []
    for zone, left, right in ZONES:
        sample = combined.copy()
        sample['direction'] = sample.y_goal.map(
            lambda y: classify_direction(y, left, right)
        )
        predictions = add_previous_penalties(sample)
        target_predictions = predictions[predictions['sample'] == 'world_cup_2022']
        compared = comparison_table(target_predictions)
        same_ids = set(compared.id) == primary_ids
        compared.to_csv(OUT / f'{zone}_comparison.csv', index=False)
        if zone == 'original':
            regenerated = compared.set_index('id').loc[primary.id]
            for column in ['direction', 'baseline_one_prediction', 'baseline_two_prediction']:
                assert regenerated[column].tolist() == primary[column].tolist()
        for baseline, result in evaluate_predictions(target_predictions).items():
            summaries.append({
                'zone': zone, 'left_boundary': left, 'right_boundary': right,
                'baseline': baseline, **result, 'same_21_observations': same_ids,
                'centre_labels_in_evaluated_sample': int((compared.direction == 'Center').sum()),
            })
    summary = pd.DataFrame(summaries)
    summary.to_csv(OUT / 'summary.csv', index=False)
    distribution = primary.groupby(['player_id', 'player'], as_index=False).agg(
        evaluated_penalties=('id', 'size'),
        population_correct=('baseline_one_correct', 'sum'),
        player_correct=('baseline_two_correct', 'sum'),
    ).sort_values(['evaluated_penalties', 'player'], ascending=[False, True])
    distribution['share_percent'] = distribution.evaluated_penalties / len(primary) * 100
    assert int(distribution.evaluated_penalties.sum()) == 21
    distribution.to_csv(OUT / 'player_distribution.csv', index=False)
    print(summary.to_string(index=False))
    print('\nOriginal 21 attempts by player:')
    print(distribution.to_string(index=False))


if __name__ == '__main__':
    main()
