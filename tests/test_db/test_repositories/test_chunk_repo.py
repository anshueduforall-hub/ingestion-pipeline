from app.pipeline.stage3_chunking.geometric_chunker import GeometricChunker
from app.models.abstractions.layout_detector import BoundingBox


def test_geometric_chunker_groups_proximate():
    chunker = GeometricChunker(proximity_threshold=30)
    boxes = [
        BoundingBox(0, 0, 100, 50, "Text", 1.0),
        BoundingBox(0, 60, 100, 110, "Text", 1.0),
        BoundingBox(200, 0, 300, 50, "Text", 1.0),
    ]
    groups = chunker.group(boxes)
    assert len(groups) == 2


def test_geometric_chunker_envelope():
    chunker = GeometricChunker()
    group = [
        BoundingBox(0, 0, 50, 50, "Text", 0.9),
        BoundingBox(0, 60, 50, 110, "Text", 0.8),
    ]
    envelope = chunker.build_envelope(group)
    assert envelope.x1 == 0
    assert envelope.y1 == 0
    assert envelope.x2 == 50
    assert envelope.y2 == 110
