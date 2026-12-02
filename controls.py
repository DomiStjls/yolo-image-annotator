from enum import Enum, auto

import cv2


class Action(Enum):

    NONE = auto()

    NEXT_BOX = auto()
    PREVIOUS_BOX = auto()

    SAVE = auto()
    SKIP = auto()

    UNDO = auto()

    MOVE_LEFT = auto()
    MOVE_RIGHT = auto()
    MOVE_UP = auto()
    MOVE_DOWN = auto()

    GROW_WIDTH = auto()
    SHRINK_WIDTH = auto()

    GROW_HEIGHT = auto()
    SHRINK_HEIGHT = auto()


class Controls:

    def __init__(self):

        self.shift = False

    def get_action(self):

        key = cv2.waitKeyEx(20)

        if key == -1:
            return Action.NONE

        # ----------------------------------
        # Navigation
        # ----------------------------------

        if key == ord("d"):
            return Action.NEXT_BOX

        if key == ord("a"):
            return Action.PREVIOUS_BOX

        if key == ord("e"):
            return Action.SAVE

        if key == ord("q"):
            return Action.SKIP

        if key == ord("z"):
            return Action.UNDO

        # ----------------------------------
        # Shift (Windows)
        # ----------------------------------

        self.shift = bool(key & 0x10000)

        # ----------------------------------
        # Left
        # ----------------------------------

        if key == 2424832:

            if self.shift:
                return Action.SHRINK_WIDTH

            return Action.MOVE_LEFT

        # ----------------------------------
        # Right
        # ----------------------------------

        if key == 2555904:

            if self.shift:
                return Action.GROW_WIDTH

            return Action.MOVE_RIGHT

        # ----------------------------------
        # Up
        # ----------------------------------

        if key == 2490368:

            if self.shift:
                return Action.SHRINK_HEIGHT

            return Action.MOVE_UP

        # ----------------------------------
        # Down
        # ----------------------------------

        if key == 2621440:

            if self.shift:
                return Action.GROW_HEIGHT

            return Action.MOVE_DOWN

        return Action.NONE
