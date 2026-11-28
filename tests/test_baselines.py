import pytest

from src.baselines import predict_baseline_one, predict_baseline_two


@pytest.mark.parametrize("history, expected", [
    ([], None),
    (["Right"], "Right"),
    (["Left", "Left", "Right"], "Left"),
    (["Right", "Left"], "Left"),
    (["Left", "Right"], "Right"),
    (["Right", "Left", "Center"], "Center"),
    (["Right", "Left", "Right", "Left", "Center"], "Left"),
])
def test_population_baseline(history, expected):
    original = history.copy()
    assert predict_baseline_one(history) == expected
    assert history == original


def test_grouped_history_is_rejected():
    with pytest.raises(TypeError):
        predict_baseline_one({1: [1, "Right"]})


@pytest.mark.parametrize("history, fallback, expected", [
    ({}, "Left", "Left"),
    ({}, None, None),
    ({1: [2, "Left", "Right"]}, "Left", "Right"),
    ({1: [3, "Center", "Center", "Right"]}, "Left", "Center"),
])
def test_player_baseline(history, fallback, expected):
    assert predict_baseline_two(history, 1, fallback) == expected
