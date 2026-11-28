"""Build available histories and compare population and individual baselines."""

import pandas as pd
from src.baselines import predict_baseline_one, predict_baseline_two

def add_previous_penalties(penalties):
    """Count each player's earlier eligible attempts in a chronological table.

    Out, missing directions, and missing player IDs do not enter history.
    Their previous_penalties value is left empty.
    The caller must sort chronologically by (match_date, kick_off, match_id,
    index) when these columns are present, and supply unique pandas row labels.
    baseline_one_prediction is the population baseline; baseline_two_prediction
    is the individual baseline. This function does not sort the input.
    """
    penalties = penalties.copy()
    penalties["baseline_one_prediction"] = None
    penalties["baseline_two_prediction"] = None
    history = {}  # player_id -> [count, first direction, second direction, ...]
    counts = []
    direction_history = []  # (match date, match ID, player ID, direction).

    for row_index, penalty in penalties.iterrows():
        player_id = penalty["player_id"]
        direction = penalty["direction"]
        if (pd.isna(player_id)
                or pd.isna(direction)
                or direction not in ("Left", "Center", "Right")):
            counts.append(None)
            continue
        # Count before adding this penalty, so it cannot count itself.
        available_attempts = [
            attempt for attempt in direction_history
            if attempt[0] < penalty["match_date"]
            or attempt[1] == penalty["match_id"]
        ]
        available_directions = [attempt[3] for attempt in available_attempts]
        player_directions = [
            attempt[3] for attempt in available_attempts if attempt[2] == player_id
        ]
        # Give both predictors the same information-availability rule.
        history[player_id] = [len(player_directions)] + player_directions
        baseline_one_prediction = predict_baseline_one(available_directions)
        penalties.loc[row_index, "baseline_one_prediction"] = baseline_one_prediction
        penalties.loc [row_index, "baseline_two_prediction"] = predict_baseline_two(history,player_id,baseline_one_prediction)
        player_history = history.get(player_id, [0])
        counts.append(player_history[0])
        player_history[0] += 1
        player_history.append(direction)
        history[player_id] = player_history
        direction_history.append(
            (penalty["match_date"], penalty["match_id"], player_id, direction)
        )

    penalties["previous_penalties"] = pd.array(counts, dtype="Int64")
    return penalties


def comparison_table(penalties):
    """Select the shared evaluation sample and mark correct predictions."""
    evaluated = penalties[
        (penalties["previous_penalties"] > 0)
        & penalties["direction"].isin(["Left", "Center", "Right"])
        & penalties["baseline_one_prediction"].notna()
        & penalties["baseline_two_prediction"].notna()
    ].copy()
    for baseline in ("one", "two"):
        evaluated[f"baseline_{baseline}_correct"] = (
            evaluated[f"baseline_{baseline}_prediction"] == evaluated["direction"]
        )
    return evaluated


def evaluate_predictions(penalties):
    """Compare accuracy on identical eligible returning-taker observations."""
    evaluated = comparison_table(penalties)
    results = {}
    for column in ("baseline_one_prediction", "baseline_two_prediction"):
        correct = evaluated[column] == evaluated["direction"]
        results[column] = {
            "correct": int(correct.sum()),
            "total": len(evaluated),
            "accuracy_percent": float(correct.mean() * 100) if len(evaluated) else None,
        }
    return results
