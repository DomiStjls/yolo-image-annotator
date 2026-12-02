import cv2

from config import (
    DATA_DIR,
    MODEL_PATH,
    CONFIDENCE,
    MOVE_STEP,
    RESIZE_STEP,
    ACCEPTED_IMAGES,
    ACCEPTED_LABELS,
)

from detector import Detector
from renderer import Renderer
from controls import Controls, Action
from editor import Editor
from saver import Saver
from image_state import ImageState


class Annotator:

    def __init__(self):

        self.detector = Detector(
            MODEL_PATH,
            CONFIDENCE,
        )

        self.renderer = Renderer()

        self.controls = Controls()

        self.editor = Editor(
            MOVE_STEP,
            RESIZE_STEP,
        )

        self.saver = Saver(
            ACCEPTED_IMAGES,
            ACCEPTED_LABELS,
        )

        self.images = sorted(path for path in DATA_DIR.glob("*") if path.suffix.lower() in {".jpg", ".jpeg", ".png", ".bmp"})

        self.image_index = 0

        self.state = None

    @property
    def active_box(self):
        return self.state.active_box

    def load_image(self):

        path = self.images[self.image_index]

        image = cv2.imread(str(path))

        if image is None:
            print(f"Пропущен нечитаемый файл: {path.name}")
            return False
        self.state = ImageState(
            path=path,
            image=image,
        )
        return True

    def detect(self):

        self.state.boxes = self.detector.predict(
            self.state.image,
        )

    def next_box(self):

        self.state.current_box = min(
            self.state.current_box + 1,
            len(self.state.boxes) - 1,
        )

    def previous_box(self):

        self.state.current_box = max(
            self.state.current_box - 1,
            0,
        )

    def process_action(self, action):

        if action == Action.NONE:
            return False

        if action == Action.NEXT_BOX:
            self.next_box()
            return False

        if action == Action.PREVIOUS_BOX:
            self.previous_box()
            return False

        if action == Action.UNDO:
            self.editor.undo(self.state)
            return False

        if action == Action.MOVE_LEFT:
            self.editor.save_state(self.state)
            self.editor.move_left(self.active_box)
            return False

        if action == Action.MOVE_RIGHT:
            self.editor.save_state(self.state)
            self.editor.move_right(self.active_box)
            return False

        if action == Action.MOVE_UP:
            self.editor.save_state(self.state)
            self.editor.move_up(self.active_box)
            return False

        if action == Action.MOVE_DOWN:
            self.editor.save_state(self.state)
            self.editor.move_down(self.active_box)
            return False

        if action == Action.GROW_WIDTH:
            self.editor.save_state(self.state)
            self.editor.grow_width(self.active_box)
            return False

        if action == Action.SHRINK_WIDTH:
            self.editor.save_state(self.state)
            self.editor.shrink_width(self.active_box)
            return False

        if action == Action.GROW_HEIGHT:
            self.editor.save_state(self.state)
            self.editor.grow_height(self.active_box)
            return False

        if action == Action.SHRINK_HEIGHT:
            self.editor.save_state(self.state)
            self.editor.shrink_height(self.active_box)
            return False

        if action == Action.SAVE:
            self.saver.save(self.state)
            return True

        if action == Action.SKIP:
            return True

        return False

    def viewer(self):

        while True:

            frame = self.renderer.render(
                self.state,
            )

            self.renderer.show(frame)

            action = self.controls.get_action()

            if self.process_action(action):
                break

        self.renderer.close()

    def run(self):

        while self.image_index < len(self.images):

            if not self.load_image():
                self.image_index += 1
                continue
            self.detect()

            if not self.state.has_boxes:
                self.image_index += 1
                continue

            self.viewer()

            self.image_index += 1

        cv2.destroyAllWindows()
