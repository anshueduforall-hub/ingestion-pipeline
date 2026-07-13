from abc import ABC, abstractmethod


class TextExtractor(ABC):
    @abstractmethod
    def extract(self, page, bbox: tuple[float, float, float, float]) -> str:
        ...
