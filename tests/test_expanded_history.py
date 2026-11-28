import pandas as pd

from experiments.expand_history import penalties_from_events
from src.evaluation import add_previous_penalties, comparison_table


def test_raw_events_extract_only_penalty_shots():
    events = [
        {'id': 'pass', 'type': {'name': 'Pass'}},
        {'id': 'open', 'type': {'name': 'Shot'}, 'shot': {'type': {'name': 'Open Play'}}},
        {'id': 'pen', 'type': {'name': 'Shot'}, 'index': 20, 'period': 1,
         'player': {'id': 5, 'name': 'Example'}, 'location': [108, 40],
         'shot': {'type': {'name': 'Penalty'}, 'end_location': [120, 42, 0.2],
                  'outcome': {'name': 'Goal'}}},
    ]
    result = penalties_from_events(events, {'match_id': 1, 'match_date': '2020-01-01'})
    assert len(result) == 1
    assert result[0]['id'] == 'pen'
    assert result[0]['player_id'] == 5
    assert result[0]['match_id'] == 1
    assert result[0]['shot_end_location'] == [120, 42, 0.2]


def test_added_history_informs_target_without_scoring_history():
    rows = pd.DataFrame({
        'id': ['past', 'target1', 'target2'], 'player_id': [5, 5, 5],
        'direction': ['Right', 'Left', 'Left'],
        'match_date': ['2020-01-01', '2022-11-21', '2022-11-25'],
        'match_id': [1, 2, 3], 'sample': ['history', 'target', 'target'],
    })
    predictions = add_previous_penalties(rows)
    target = predictions[predictions['sample'] == 'target']
    assert target.previous_penalties.tolist() == [1, 2]
    assert target.baseline_two_prediction.tolist() == ['Right', 'Left']
    assert comparison_table(target).id.tolist() == ['target1', 'target2']
