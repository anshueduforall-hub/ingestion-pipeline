from app.models.abstractions.embedding_model import EmbeddingModel
from app.models.registry import ModelRegistry


class OpenAIEmbedder(EmbeddingModel):
    def __init__(self, model: str = "text-embedding-3-small"):
        self.model = model
        self._client = None

    def _lazy_load(self):
        if self._client is None:
            from openai import OpenAI
            from app.config import settings
            self._client = OpenAI(api_key=settings.openai_api_key)

    @property
    def dimensions(self) -> int:
        return 1536

    def embed(self, texts: list[str]) -> list[list[float]]:
        self._lazy_load()
        response = self._client.embeddings.create(model=self.model, input=texts)
        return [d.embedding for d in response.data]


ModelRegistry.register_embedder("openai", OpenAIEmbedder)
