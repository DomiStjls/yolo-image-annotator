from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from bbox import BoundingBox


@dataclass
class ImageState:

    path: Path

    image: np.ndarray

    boxes: list[BoundingBox] = field(default_factory=list)

    current_box: int = 0

    undo_stack: list[BoundingBox] = field(default_factory=list)

    @property
    def active_box(self):
        return self.boxes[self.current_box]

    @property
    def has_boxes(self):
        return len(self.boxes) > 0
