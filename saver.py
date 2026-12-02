from pathlib import Path
import shutil


class Saver:

    def __init__(self, image_dir, label_dir):

        self.image_dir = Path(image_dir)

        self.label_dir = Path(label_dir)

    def save(self, state):

        cls, x, y, w, h = state.active_box.to_yolo()

        label = self.label_dir / f"{state.path.stem}.txt"

        with open(label, "w") as f:
            f.write(f"{cls} {x:.6f} {y:.6f} {w:.6f} {h:.6f}\n")

        shutil.copy(
            state.path,
            self.image_dir / state.path.name,
        )
