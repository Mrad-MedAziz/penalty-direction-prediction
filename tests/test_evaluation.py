import pandas as pd
import pytest

from src.evaluation import comparison_table, evaluate_predictions


def test_accuracy_uses_identical_eligible_rows():
    penalties = pd.DataFrame({
        "previous_penalties": [1, 2, 1, 0, 1, 1],
        "direction": ["Left", "Right", "Center", "Right", "Out", "Left"],
        "baseline_one_prediction": ["Left", "Left", "Center", "Right", "Out", "Left"],
        "baseline_two_prediction": ["Right", "Right", "Center", "Right", "Out", None],
    })
    results = evaluate_predictions(penalties)
    comparison = comparison_table(penalties)
    assert comparison.index.tolist() == [0, 1, 2]
    assert comparison["baseline_one_correct"].tolist() == [True, False, True]
    assert comparison["baseline_two_correct"].tolist() == [False, True, True]
    for result in results.values():
        assert result["total"] == 3
        assert result["correct"] == 2
        assert result["accuracy_percent"] == pytest.approx(200 / 3)


def test_no_evaluated_observations_has_no_accuracy():
    penalties = pd.DataFrame({
        "previous_penalties": [0], "direction": ["Left"],
        "baseline_one_prediction": [None], "baseline_two_prediction": [None],
    })
    for result in evaluate_predictions(penalties).values():
        assert result == {"correct": 0, "total": 0, "accuracy_percent": None}
