from app.models.abstractions.layout_detector import BoundingBox


class GeometricChunker:
    def __init__(self, proximity_threshold: float = 30.0):
        self.proximity_threshold = proximity_threshold

    def group(self, boxes: list[BoundingBox]) -> list[list[BoundingBox]]:
        if not boxes:
            return []

        sorted_boxes = sorted(boxes, key=lambda b: (b.page_idx, b.y1, b.x1))
        groups: list[list[BoundingBox]] = []
        current: list[BoundingBox] = [sorted_boxes[0]]

        for box in sorted_boxes[1:]:
            prev = current[-1]
            y_gap = box.y1 - prev.y2
            if box.page_idx == prev.page_idx and abs(y_gap) <= self.proximity_threshold:
                current.append(box)
            else:
                groups.append(current)
                current = [box]

        if current:
            groups.append(current)

        return groups

    def build_envelope(self, group: list[BoundingBox]) -> BoundingBox:
        x1 = min(b.x1 for b in group)
        y1 = min(b.y1 for b in group)
        x2 = max(b.x2 for b in group)
        y2 = max(b.y2 for b in group)
        label = group[0].label
        conf = max(b.confidence for b in group)
        return BoundingBox(x1, y1, x2, y2, label, conf, page_idx=group[0].page_idx)
