"""Historical frequency rules: baseline_one is population; baseline_two is individual."""


def predict_baseline_one(history):
    """Population baseline (baseline_one) from eligible oldest-to-newest directions.

    Example: ["Right", "Left", "Right"]. The current penalty must not
    be included. Ties use the most recently observed tied direction.
    """
    if not isinstance(history, (list, tuple)):
        raise TypeError("history must be a chronological list of directions")
    if not history:
        return None

    direction_count = {"Right": [0, 0], "Left": [0, 0], "Center": [0, 0]}
    count = 0
    for direction in history:
        if direction not in direction_count:
            raise ValueError("history must contain only Left, Center, or Right")
        count += 1
        direction_count[direction][0] += 1
        direction_count[direction][1] = count

    # Compare frequency first, then last-seen position if frequencies tie.
    return max(
        direction_count,
        key=lambda direction: (
            direction_count[direction][0],
            direction_count[direction][1],
        ),
    )


def predict_baseline_two(history, player_id, population_prediction):
    """Individual baseline (baseline_two), with population fallback if history is empty."""
    player_history = history.get(player_id, [0])
    prediction = predict_baseline_one(player_history[1:])
    return prediction if prediction is not None else population_prediction
