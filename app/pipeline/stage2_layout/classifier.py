from app.models.abstractions.layout_detector import BoundingBox

_DIAGRAM_LABELS = {"Figure", "Diagram", "Graph", "Chart", "Illustration", "Photo"}


def is_diagram(bbox: BoundingBox) -> bool:
    return bbox.label in _DIAGRAM_LABELS
