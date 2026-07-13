from abc import ABC, abstractmethod

import numpy as np


class BoundingBox:
    def __init__(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        label: str,
        confidence: float,
        page_idx: int = 0,
    ):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.label = label
        self.confidence = confidence
        self.page_idx = page_idx

    @property
    def width(self) -> float:
        return self.x2 - self.x1

    @property
    def height(self) -> float:
        return self.y2 - self.y1

    @property
    def area(self) -> float:
        return self.width * self.height

    def iou(self, other: "BoundingBox") -> float:
        xi1 = max(self.x1, other.x1)
        yi1 = max(self.y1, other.y1)
        xi2 = min(self.x2, other.x2)
        yi2 = min(self.y2, other.y2)
        if xi1 < xi2 and yi1 < yi2:
            inter = (xi2 - xi1) * (yi2 - yi1)
            union = self.area + other.area - inter
            return inter / union if union > 0 else 0.0
        return 0.0

    def __repr__(self: "BoundingBox") -> str:
        return f"BBox({self.label}, {self.confidence:.2f}, ({self.x1:.1f},{self.y1:.1f})-({self.x2:.1f},{self.y2:.1f}))"


class LayoutDetector(ABC):
    @abstractmethod
    def detect(self, image: np.ndarray) -> list[BoundingBox]:
        ...
