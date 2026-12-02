from pathlib import Path

import cv2
import numpy as np

from bbox import BoundingBox


def main():
    root = Path('demo')
    images, labels = root / 'images', root / 'labels'
    images.mkdir(parents=True, exist_ok=True)
    labels.mkdir(parents=True, exist_ok=True)
    for index, (left, top, right, bottom) in enumerate(((45, 70, 160, 180), (180, 90, 300, 210)), 1):
        frame = np.full((240, 360, 3), 250, dtype=np.uint8)
        cv2.rectangle(frame, (left, top), (right, bottom), (30, 65, 200), -1)
        if not cv2.imwrite(str(images / f'frame-{index}.png'), frame):
            raise OSError('Could not write an image')
        box = BoundingBox(0, 'rectangle', 1.0, left / 360, top / 240, right / 360, bottom / 240)
        cls, x, y, w, h = box.to_yolo()
        (labels / f'frame-{index}.txt').write_text(f'{cls} {x:.6f} {y:.6f} {w:.6f} {h:.6f}\n', encoding='utf-8')


if __name__ == '__main__':
    main()
