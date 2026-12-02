from ultralytics import YOLO

from bbox import BoundingBox


class Detector:

    def __init__(self, model_path, confidence):

        self.model = YOLO(model_path)

        self.confidence = confidence

    def predict(self, image):

        result = self.model(
            image,
            conf=self.confidence,
            verbose=False,
        )[0]

        summary = result.summary(normalize=True)

        summary = sorted(
            summary,
            key=lambda x: x["confidence"],
            reverse=True,
        )

        boxes = []

        for obj in summary:

            box = obj["box"]

            boxes.append(
                BoundingBox(
                    cls=obj["class"],
                    cls_name=obj["name"],
                    conf=obj["confidence"],
                    x1=box["x1"],
                    y1=box["y1"],
                    x2=box["x2"],
                    y2=box["y2"],
                )
            )

        return boxes
