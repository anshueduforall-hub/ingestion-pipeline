import numpy as np

from app.models.abstractions.layout_detector import BoundingBox, LayoutDetector
from app.models.registry import ModelRegistry


class YOLOv8Detector(LayoutDetector):
    def __init__(self, weights: str = "models_cache/yolov8n-doclaynet.pt"):
        self.weights = weights
        self._model = None

    def _lazy_load(self):
        if self._model is None:
            from ultralytics import YOLO
            self._model = YOLO(self.weights)

    def detect(self, image: np.ndarray) -> list[BoundingBox]:
        self._lazy_load()
        results = self._model(image)[0]
        boxes = []
        for det in results.boxes:
            x1, y1, x2, y2 = det.xyxy[0].tolist()
            label_idx = int(det.cls[0].item())
            label = results.names[label_idx]
            conf = det.conf[0].item()
            boxes.append(BoundingBox(x1, y1, x2, y2, label, conf))
        return boxes


class LayoutParserDetector(LayoutDetector):
    def __init__(self, config_path: str = "publaynet_config.yaml", model_path: str = "publaynet_model_final.pth", threshold: float = 0.4):
        self.config_path = config_path
        self.model_path = model_path
        self.threshold = threshold
        self._model = None

    def _lazy_load(self):
        if self._model is None:
            import layoutparser as lp
            self._model = lp.Detectron2LayoutModel(
                config_path=self.config_path,
                model_path=self.model_path,
                extra_config=["MODEL.ROI_HEADS.SCORE_THRESH_TEST", self.threshold],
                label_map={0: "Text", 1: "Title", 2: "List", 3: "Table", 4: "Figure"},
            )

    def detect(self, image: np.ndarray) -> list[BoundingBox]:
        self._lazy_load()
        layout = self._model.detect(image)
        return [
            BoundingBox(b.coordinates[0], b.coordinates[1], b.coordinates[2], b.coordinates[3], b.type, b.score)
            for b in layout
        ]


ModelRegistry.register_detector("yolov8", YOLOv8Detector)
ModelRegistry.register_detector("layoutparser", LayoutParserDetector)
