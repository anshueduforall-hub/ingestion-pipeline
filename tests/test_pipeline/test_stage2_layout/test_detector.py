from app.pipeline.stage2_layout.detector import YOLOv8Detector
from app.pipeline.stage2_layout.bbox_merger import merge_boxes, should_merge
from app.models.abstractions.layout_detector import BoundingBox


def test_bbox_iou():
    a = BoundingBox(0, 0, 10, 10, "Text", 1.0)
    b = BoundingBox(5, 5, 15, 15, "Text", 1.0)
    assert a.iou(b) > 0


def test_bbox_no_overlap():
    a = BoundingBox(0, 0, 10, 10, "Text", 1.0)
    b = BoundingBox(20, 20, 30, 30, "Text", 1.0)
    assert a.iou(b) == 0.0


def test_should_merge_overlap():
    a = BoundingBox(0, 0, 10, 10, "Text", 1.0)
    b = BoundingBox(5, 5, 15, 15, "Text", 1.0)
    assert should_merge(a, b) is True


def test_should_merge_proximity():
    a = BoundingBox(0, 0, 100, 50, "Text", 1.0)
    b = BoundingBox(0, 60, 100, 110, "Text", 1.0)
    assert should_merge(a, b) is True


def test_should_not_merge_far():
    a = BoundingBox(0, 0, 100, 50, "Text", 1.0)
    b = BoundingBox(0, 200, 100, 250, "Text", 1.0)
    assert should_merge(a, b) is False


def test_merge_boxes_composite():
    boxes = [
        BoundingBox(0, 0, 50, 50, "Text", 0.9),
        BoundingBox(0, 60, 50, 110, "Text", 0.8),
    ]
    merged = merge_boxes(boxes)
    assert len(merged) == 1
    assert merged[0].y1 == 0
    assert merged[0].y2 == 110


def test_merge_boxes_separate():
    boxes = [
        BoundingBox(0, 0, 50, 50, "Text", 0.9),
        BoundingBox(200, 0, 250, 50, "Figure", 0.9),
    ]
    merged = merge_boxes(boxes)
    assert len(merged) == 2
