from pathlib import Path
from config import (
    DATA_DIR,
    ACCEPTED_IMAGES,
    ACCEPTED_LABELS,
    REVIEW_IMAGES,
    REVIEW_LABELS,
)


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not any(path.is_file() and path.suffix.lower() in {'.jpg', '.jpeg', '.png', '.bmp'}
               for path in DATA_DIR.iterdir()):
        print(f'Добавь изображения в каталог {DATA_DIR.resolve()} и запусти программу снова.')
        return
    from annotator import Annotator

    for folder in (
        ACCEPTED_IMAGES,
        ACCEPTED_LABELS,
        REVIEW_IMAGES,
        REVIEW_LABELS,
    ):
        Path(folder).mkdir(parents=True, exist_ok=True)

    annotator = Annotator()
    annotator.run()


if __name__ == "__main__":
    main()
