from pathlib import Path

# ==========================
# DATASET
# ==========================

DATA_DIR = Path("data")

ACCEPTED_IMAGES = Path("accepted/images")
ACCEPTED_LABELS = Path("accepted/labels")

REVIEW_IMAGES = Path("review/images")
REVIEW_LABELS = Path("review/labels")


# ==========================
# YOLO
# ==========================

MODEL_PATH = "yolo11n.pt"

CONFIDENCE = 0.15


# ==========================
# WINDOW
# ==========================

WINDOW_NAME = "YOLO Annotator"

WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 900


# ==========================
# EDITOR
# ==========================

MOVE_STEP = 0.003

RESIZE_STEP = 0.003


# ==========================
# COLORS (BGR)
# ==========================

ACTIVE_BOX = (0, 0, 255)

OTHER_BOX = (170, 170, 170)

TEXT = (255, 255, 255)

STATUS_BAR = (40, 40, 40)

BACKGROUND = (20, 20, 20)


# ==========================
# FONT
# ==========================

FONT_SCALE = 0.7

FONT_THICKNESS = 2
