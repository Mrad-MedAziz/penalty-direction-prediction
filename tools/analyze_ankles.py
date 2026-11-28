"""Measure image-plane ankle vectors from manually annotated sequence 3."""
from math import atan2, degrees, hypot
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / 'data/processed/manual_annotations/sequence_03'


def ankle_measurement(left, right):
    """Vector from anatomical left ankle to right ankle, with image Y upward."""
    dx = right['x'] - left['x']
    dy = right['y'] - left['y']
    distance = hypot(dx, dy)
    angle = degrees(atan2(dy, dx)) if distance > 0 else None
    return {'vector_x_pixels': dx, 'vector_y_pixels': dy,
            'ankle_separation_pixels': distance, 'ankle_line_angle_degrees': angle}


def angle_change(current, previous):
    """Shortest signed angle difference in [-180, 180), not physical rotation."""
    return (current - previous + 180) % 360 - 180


def main():
    points = pd.read_csv(FOLDER / 'all_points.csv')
    measurements = []
    previous = None
    for photo, frame in points.groupby('photo', sort=True):
        frame = frame.copy()
        frame['label'] = frame['point'].str.strip().str.lower()
        assert set(frame.label) == {'left ankle', 'right ankle'} and len(frame) == 2
        named = frame.set_index('label')
        measurement = ankle_measurement(named.loc['left ankle'], named.loc['right ankle'])
        angle = measurement['ankle_line_angle_degrees']
        change = angle_change(angle, previous) if angle is not None and previous is not None else None
        measurements.append({'sequence': 3, 'photo': int(photo), **measurement,
                             'change_from_previous_degrees': change})
        previous = angle
    result = pd.DataFrame(measurements)
    result.to_csv(FOLDER / 'ankle_measurements.csv', index=False)
    (FOLDER / 'MEASUREMENT_NOTES.txt').write_text('''IMAGE-PLANE ANKLE MEASUREMENTS

Source: your manually updated sequence 3 points, all_points.csv.
Left/right are matched by point labels, not CSV row order.
Coordinates are centred image pixels, X right and Y upward.
Vector = right ankle - left ankle.
Separation = sqrt(dx*dx + dy*dy), in pixels.
Angle = atan2(dy, dx), in degrees from +X; counterclockwise is positive.
Angle change is the shortest signed difference in [-180,180), avoiding a
spurious large jump at the -180/180 boundary. No change is reported for photo 1.

This vector joins two separate moving ankles; it is not either foot's axis or
a rigid body segment. A large angle change can result from legs crossing, small
ankle separation, or annotation uncertainty. It does not prove body rotation.
Camera perspective, camera movement and motion blur also affect measurements.
No physical angular velocity, shot prediction, or causal conclusion is calculated.
Heel-to-toe annotations would be needed for apparent foot orientation.
''', encoding='utf-8')
    print(result.round(2).to_string(index=False))


if __name__ == '__main__':
    main()
