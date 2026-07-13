from app.models.abstractions.layout_detector import BoundingBox


_Y_THRESHOLD = 20.0


def should_merge(a: BoundingBox, b: BoundingBox) -> bool:
    iou = a.iou(b)
    if iou > 0.0:
        return True
    y_gap = max(a.y1, b.y1) - min(a.y2, b.y2)
    x_overlap = min(a.x2, b.x2) - max(a.x1, b.x1)
    if x_overlap > 0 and abs(y_gap) <= _Y_THRESHOLD:
        return True
    return False


def merge_boxes(boxes: list[BoundingBox]) -> list[BoundingBox]:
    if not boxes:
        return []

    merged = []
    used = [False] * len(boxes)

    for i in range(len(boxes)):
        if used[i]:
            continue
        group = [boxes[i]]
        used[i] = True
        for j in range(i + 1, len(boxes)):
            if not used[j] and should_merge(boxes[i], boxes[j]):
                group.append(boxes[j])
                used[j] = True

        if len(group) == 1:
            merged.append(group[0])
        else:
            x1 = min(b.x1 for b in group)
            y1 = min(b.y1 for b in group)
            x2 = max(b.x2 for b in group)
            y2 = max(b.y2 for b in group)
            labels = [b.label for b in group]
            label = labels[0] if len(set(labels)) == 1 else "Composite"
            conf = max(b.confidence for b in group)
            merged.append(BoundingBox(x1, y1, x2, y2, label, conf, page_idx=group[0].page_idx))

    return merged
