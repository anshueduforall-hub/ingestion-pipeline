import uuid
from unittest.mock import MagicMock

from app.models.registry import ModelRegistry
from app.models.abstractions.layout_detector import LayoutDetector, BoundingBox


class MockDetector(LayoutDetector):
    def detect(self, image):
        return [
            BoundingBox(100, 200, 300, 400, "Text", 0.95),
            BoundingBox(350, 200, 500, 400, "Figure", 0.90),
        ]


def test_registry_register_and_get():
    ModelRegistry.register_detector("mock", MockDetector)
    detector = ModelRegistry.get_detector("mock")
    assert isinstance(detector, MockDetector)


def test_registry_unregistered_raises():
    try:
        ModelRegistry.get_detector("nonexistent")
        assert False, "Should have raised KeyError"
    except KeyError:
        pass


def test_mock_detector_returns_boxes():
    detector = MockDetector()
    import numpy as np
    image = np.zeros((500, 500, 3), dtype=np.uint8)
    boxes = detector.detect(image)
    assert len(boxes) == 2
    assert boxes[0].label == "Text"
    assert boxes[0].confidence == 0.95
    assert boxes[1].label == "Figure"
