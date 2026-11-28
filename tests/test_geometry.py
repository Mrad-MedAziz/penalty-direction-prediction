"""Synthetic examples from the discussion, ready for your implementation."""

import pytest

from src.geometry import classify_direction, estimate_direction

@pytest.mark.parametrize(
    "location, end_location, expected",
    [
        ((108, 40), (120, 41.8, 0.2), 41.8),  # Already at the goal line.
        ((108, 40), (114, 41, 0.2), 42),      # Ends early: extrapolate.
        ((108, 40), (108, 39, 0.2), None),    # No forward movement.
        ((108, 40), (107, 39, 0.2), None),    # Backward movement.
        (None, (120, 40), None),
        ((108, 40), float("nan"), None),
    ],
)
def test_estimate_direction(location, end_location, expected):
    result = estimate_direction(location, end_location)
    if expected is None:
        assert result is None
    else:
        assert result == pytest.approx(expected)


@pytest.mark.parametrize("y_goal, expected", [
    (None, None), (float("nan"), None),
    (35.9, "Out"), (44.1, "Out"),
    (36, "Left"), (44, "Right"),
    (38.95, "Center"), (41.05, "Center"),
])
def test_classify_direction(y_goal, expected):
    assert classify_direction(y_goal, 38.95, 41.05) == expected
