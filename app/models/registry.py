from app.models.abstractions.embedding_model import EmbeddingModel
from app.models.abstractions.layout_detector import LayoutDetector
from app.models.abstractions.llm import LLM
from app.models.abstractions.storage import StorageBackend
from app.models.abstractions.text_extractor import TextExtractor


class ModelRegistry:
    _detectors: dict[str, type[LayoutDetector]] = {}
    _extractors: dict[str, type[TextExtractor]] = {}
    _embedders: dict[str, type[EmbeddingModel]] = {}
    _llms: dict[str, type[LLM]] = {}
    _storage: dict[str, type[StorageBackend]] = {}

    @classmethod
    def register_detector(cls, name: str, impl: type[LayoutDetector]):
        cls._detectors[name] = impl

    @classmethod
    def register_extractor(cls, name: str, impl: type[TextExtractor]):
        cls._extractors[name] = impl

    @classmethod
    def register_embedder(cls, name: str, impl: type[EmbeddingModel]):
        cls._embedders[name] = impl

    @classmethod
    def register_llm(cls, name: str, impl: type[LLM]):
        cls._llms[name] = impl

    @classmethod
    def register_storage(cls, name: str, impl: type[StorageBackend]):
        cls._storage[name] = impl

    @classmethod
    def get_detector(cls, name: str, **kwargs) -> LayoutDetector:
        if name not in cls._detectors:
            msg = f"No detector registered for '{name}'. Available: {list(cls._detectors)}"
            raise KeyError(msg)
        return cls._detectors[name](**kwargs)

    @classmethod
    def get_extractor(cls, name: str, **kwargs) -> TextExtractor:
        if name not in cls._extractors:
            msg = f"No extractor registered for '{name}'. Available: {list(cls._extractors)}"
            raise KeyError(msg)
        return cls._extractors[name](**kwargs)

    @classmethod
    def get_embedder(cls, name: str, **kwargs) -> EmbeddingModel:
        if name not in cls._embedders:
            msg = f"No embedder registered for '{name}'. Available: {list(cls._embedders)}"
            raise KeyError(msg)
        return cls._embedders[name](**kwargs)

    @classmethod
    def get_llm(cls, name: str, **kwargs) -> LLM:
        if name not in cls._llms:
            msg = f"No LLM registered for '{name}'. Available: {list(cls._llms)}"
            raise KeyError(msg)
        return cls._llms[name](**kwargs)

    @classmethod
    def get_storage(cls, name: str, **kwargs) -> StorageBackend:
        if name not in cls._storage:
            msg = f"No storage backend registered for '{name}'. Available: {list(cls._storage)}"
            raise KeyError(msg)
        return cls._storage[name](**kwargs)
