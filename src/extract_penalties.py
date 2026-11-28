"""Load StatsBomb events and prepare the penalty sample."""
import pandas as pd

PENALTY_COLUMNS = [
    "id", "match_id", "period", "player", "player_id", "team",
    "location", "shot_technique", "shot_body_part", "shot_outcome",
    "shot_end_location", "duration", "index",
]

def extract_penalties(events):
    """Return penalty shots in event order, retaining their original index."""
    if "shot_type" not in events.columns:
        return pd.DataFrame(columns=PENALTY_COLUMNS)
    penalties = events[events["shot_type"] == "Penalty"].sort_values(
        by="index", kind="stable"
    )
    penalties_extracted = penalties.reindex(columns=PENALTY_COLUMNS).copy()
    return penalties_extracted


def load_penalties(data_base, match_ids):
    """Load each match and combine only its penalty shots."""
    penalties = []
    for match_id in match_ids:
        event = data_base.events(match_id=match_id)
        penalties_extracted = extract_penalties(event)
        penalties.append(penalties_extracted)
    if not penalties:
        return pd.DataFrame(columns=PENALTY_COLUMNS)
    return pd.concat(penalties, ignore_index=True)


def save_penalties(penalties, output_path):
    """Save the penalty table as CSV without pandas row numbers."""
    penalties.to_csv(output_path, index=False)
