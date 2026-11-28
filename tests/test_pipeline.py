import pandas as pd

from run_pilot import add_columns
from src.extract_penalties import extract_penalties, load_penalties, save_penalties


def test_penalties_from_multiple_matches(tmp_path):
    class ExampleData:
        def events(self, match_id):
            if match_id == 2:
                return pd.DataFrame([{"type": "Pass"}])
            return pd.DataFrame([
                {"id": "forward", "match_id": match_id, "period": 3, "index": 10,
                 "shot_type": "Penalty", "location": [108, 40],
                 "shot_end_location": [114, 41, 0.2]},
                {"id": "nonforward", "match_id": match_id, "period": 5, "index": 20,
                 "shot_type": "Penalty", "location": [108, 40],
                 "shot_end_location": [108, 39, 0.2]},
                {"shot_type": "Open Play", "index": 30},
            ])

    penalties = load_penalties(ExampleData(), [1, 2])
    add_columns(penalties)
    assert len(penalties) == 2
    assert penalties.loc[0, "y_goal"] == 42
    assert penalties.loc[0, "direction"] == "Right"
    assert pd.isna(penalties.loc[1, "direction"])
    assert penalties["period"].tolist() == [3, 5]
    destination = tmp_path / "penalties.csv"
    save_penalties(penalties, destination)
    saved = pd.read_csv(destination)
    assert saved["id"].tolist() == ["forward", "nonforward"]
    assert not any(name.startswith("Unnamed:") for name in saved.columns)


def test_empty_match_selection():
    penalties = load_penalties(None, [])
    add_columns(penalties)
    assert penalties.empty
    assert {"y_goal", "direction"} <= set(penalties.columns)


def test_penalties_sorted_by_event_index():
    events = pd.DataFrame([
        {"id": "later", "index": 200, "shot_type": "Penalty"},
        {"id": "pass", "index": 50, "shot_type": None},
        {"id": "earlier", "index": 100, "shot_type": "Penalty"},
    ])
    penalties = extract_penalties(events)
    assert penalties["id"].tolist() == ["earlier", "later"]
    assert penalties["index"].tolist() == [100, 200]
