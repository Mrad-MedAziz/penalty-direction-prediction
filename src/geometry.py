"""Estimate goal-line y coordinates and label shots from the shooter's viewpoint."""

from math import isfinite


def estimate_direction(location, end_location):
    """Extrapolate to x=120; return None if the shot does not move forward."""
    if not isinstance(location, (list, tuple)) or len(location) < 2:
        return None
    if not isinstance(end_location, (list, tuple)) or len(end_location) < 2:
        return None
    x0, y0 = location[:2]
    x1, y1 = end_location[:2]  # Ignore height for horizontal direction.
    if any(value is None or not isfinite(value) for value in (x0, y0, x1, y1)):
        return None
    if x1 <= x0:
        return None
    return float(y0 + (120.0 - x0) * (y1 - y0) / (x1 - x0))


def classify_direction(y_goal, left_boundary, right_boundary):
    """Return Left, Center, Right, Out, or None for an unavailable estimate.

    Pass 38.95 and 41.05 for your chosen centre zone (about +/-0.96 m).
    Centre includes both boundaries. Out means wide, not above the crossbar.
    """
    if y_goal is None or not isfinite(y_goal):
        return None
    # The goalposts are at y=36 and y=44 on the standardized pitch.
    if y_goal < 36 or y_goal > 44:
        return "Out"
    elif y_goal > right_boundary:
        return "Right"
    elif y_goal < left_boundary:
        return "Left"
    else:
        return "Center"

