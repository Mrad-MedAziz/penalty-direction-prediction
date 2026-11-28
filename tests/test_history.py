import pandas as pd

from src.evaluation import add_previous_penalties


def test_history_uses_only_earlier_eligible_attempts():
    penalties = pd.DataFrame({
        "player_id": [1, 2, 1, 1, 1, 2, None, 1],
        "direction": ["Left", "Out", "Out", "Right", "Center", "Left", "Left", None],
        "match_date": ["2022-12-18"] * 8,
        "match_id": [1] * 8,
        "index": list(range(8)),
    })
    result = add_previous_penalties(penalties)
    counts = result["previous_penalties"]
    assert counts.iloc[[0, 3, 4, 5]].tolist() == [0, 1, 2, 0]
    assert counts.iloc[[1, 2, 6, 7]].isna().all()
    assert (counts > 0).sum() == 2
    assert "previous_penalties" not in penalties.columns


def test_empty_history():
    penalties = pd.DataFrame(columns=["player_id", "direction"])
    result = add_previous_penalties(penalties)
    assert result.empty
    assert "previous_penalties" in result.columns


def test_population_history_excludes_other_same_day_matches():
    penalties = pd.DataFrame({
        "player_id": [1, 2, 3, 4],
        "direction": ["Left", "Right", "Center", "Left"],
        "match_date": ["2022-12-01", "2022-12-02", "2022-12-02", "2022-12-02"],
        "match_id": [3, 1, 2, 2],
        "index": [10, 10, 10, 20],
    })
    result = add_previous_penalties(penalties)
    assert pd.isna(result.iloc[0]["baseline_one_prediction"])
    # Match 2 cannot use match 1's same-day Right, even if processed earlier.
    assert result.iloc[2]["baseline_one_prediction"] == "Left"
    # Its next attempt can use Center from earlier in match 2 (tie by recency).
    assert result.iloc[3]["baseline_one_prediction"] == "Center"


def test_player_history_excludes_other_same_day_match():
    penalties = pd.DataFrame({
        "player_id": [1, 2, 2, 2],
        "direction": ["Left", "Right", "Center", "Right"],
        "match_date": ["2022-12-01"] + ["2022-12-02"] * 3,
        "match_id": [1, 2, 3, 3],
    })
    result = add_previous_penalties(penalties)
    assert result.loc[2, "baseline_two_prediction"] == "Left"  # Fallback.
    assert result.loc[2, "previous_penalties"] == 0
    assert result.loc[3, "baseline_two_prediction"] == "Center"
    assert result.loc[3, "previous_penalties"] == 1
