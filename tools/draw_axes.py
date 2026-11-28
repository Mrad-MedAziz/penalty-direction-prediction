"""Draw centre axes on a copy of the original demonstration photo."""
from pathlib import Path
import cv2

ROOT = Path(__file__).resolve().parents[1]


def main():
    source = ROOT / "photos_orientation/sequence_03/photo_01.jpg"
    image = cv2.imread(str(source))
    if image is None:
        raise FileNotFoundError(source)
    height, width = image.shape[:2]
    cx, cy = width // 2, height // 2
    cv2.arrowedLine(image, (0, cy), (width - 1, cy), (0, 0, 255), 2, tipLength=0.02)
    cv2.arrowedLine(image, (cx, height - 1), (cx, 0), (0, 0, 255), 2, tipLength=0.02)
    destination = ROOT / "output/annotations/photo_01_with_axes.jpg"
    destination.parent.mkdir(parents=True, exist_ok=True)
    if not cv2.imwrite(str(destination), image):
        raise OSError(f"Could not save {destination}")
    print(destination)


if __name__ == "__main__":
    main()
