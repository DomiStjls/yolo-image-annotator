import cv2

from config import (
    ACTIVE_BOX,
    OTHER_BOX,
    STATUS_BAR,
    TEXT,
    WINDOW_NAME,
    FONT_SCALE,
    FONT_THICKNESS,
)


class Renderer:

    def __init__(self):
        cv2.namedWindow(WINDOW_NAME, cv2.WINDOW_NORMAL)

    def render(self, state):

        image = state.image.copy()

        self.draw_boxes(image, state)

        self.draw_status(image, state)

        return image

    def draw_boxes(self, image, state):

        h, w = image.shape[:2]

        for i, box in enumerate(state.boxes):

            x1 = int(box.x1 * w)
            y1 = int(box.y1 * h)
            x2 = int(box.x2 * w)
            y2 = int(box.y2 * h)

            if i == state.current_box:
                color = ACTIVE_BOX
                thickness = 3
            else:
                color = OTHER_BOX
                thickness = 2

            cv2.rectangle(
                image,
                (x1, y1),
                (x2, y2),
                color,
                thickness,
            )

            text = (
                f"{i + 1} "
                f"{box.cls_name} "
                f"{box.conf:.2f}"
            )

            self.draw_label(
                image,
                text,
                x1,
                y1,
                color,
            )

    def draw_label(
        self,
        image,
        text,
        x,
        y,
        color,
    ):

        (tw, th), _ = cv2.getTextSize(
            text,
            cv2.FONT_HERSHEY_SIMPLEX,
            FONT_SCALE,
            FONT_THICKNESS,
        )

        y = max(th + 8, y)

        cv2.rectangle(
            image,
            (x, y - th - 8),
            (x + tw + 8, y),
            color,
            -1,
        )

        cv2.putText(
            image,
            text,
            (x + 4, y - 4),
            cv2.FONT_HERSHEY_SIMPLEX,
            FONT_SCALE,
            (255, 255, 255),
            FONT_THICKNESS,
        )

    def draw_status(
        self,
        image,
        state,
    ):

        h, w = image.shape[:2]

        cv2.rectangle(
            image,
            (0, h - 40),
            (w, h),
            STATUS_BAR,
            -1,
        )

        info = (
            f"{state.path.name}    "
            f"Box {state.current_box + 1}/{len(state.boxes)}"
        )

        cv2.putText(
            image,
            info,
            (10, h - 12),
            cv2.FONT_HERSHEY_SIMPLEX,
            FONT_SCALE,
            TEXT,
            FONT_THICKNESS,
        )

    def show(self, image):

        cv2.imshow(
            WINDOW_NAME,
            image,
        )

    def close(self):

        cv2.destroyWindow(
            WINDOW_NAME,
        )
