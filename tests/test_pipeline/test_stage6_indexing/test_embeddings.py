from app.pipeline.stage6_indexing.embeddings import OpenAIEmbedder


def test_openai_embedder_dimensions():
    embedder = OpenAIEmbedder()
    assert embedder.dimensions == 1536
