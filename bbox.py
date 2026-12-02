from dataclasses import dataclass


@dataclass
class BoundingBox:
    cls: int
    cls_name: str
    conf: float
    x1: float
    y1: float
    x2: float
    y2: float

    @property
    def width(self):
        return self.x2 - self.x1

    @property
    def height(self):
        return self.y2 - self.y1

    def move(self, dx, dy):
        self.x1 += dx
        self.x2 += dx
        self.y1 += dy
        self.y2 += dy

    def resize(self, dw, dh):
        self.x2 += dw
        self.y2 += dh

    def clip(self):
        self.x1 = max(0.0, min(1.0, self.x1))
        self.y1 = max(0.0, min(1.0, self.y1))
        self.x2 = max(0.0, min(1.0, self.x2))
        self.y2 = max(0.0, min(1.0, self.y2))

        if self.x2 < self.x1:
            self.x1, self.x2 = self.x2, self.x1

        if self.y2 < self.y1:
            self.y1, self.y2 = self.y2, self.y1

    def copy(self):
        return BoundingBox(
            self.cls,
            self.cls_name,
            self.conf,
            self.x1,
            self.y1,
            self.x2,
            self.y2,
        )

    def to_yolo(self):
        w = self.width
        h = self.height
        x = self.x1 + w / 2
        y = self.y1 + h / 2
        return self.cls, x, y, w, h
