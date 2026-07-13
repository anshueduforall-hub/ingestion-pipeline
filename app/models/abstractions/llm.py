from abc import ABC, abstractmethod


class LLM(ABC):
    @abstractmethod
    def generate(self, prompt: str, system: str | None = None) -> str:
        ...

    @abstractmethod
    def generate_multimodal(self, image_url: str, prompt: str) -> str:
        ...
