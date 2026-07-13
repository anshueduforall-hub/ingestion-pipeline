from app.db.repositories.chunk_repo import ChunkRepo
from app.db.repositories.relationship_repo import RelationshipRepo
from app.db.session import get_db
from app.pipeline.stage6_indexing.embeddings import ModelRegistry


class RetrievalService:
    async def search(self, query: str, top_k: int = 5, expand_hops: bool = True) -> list[dict]:
        db = get_db()
        embedder = ModelRegistry.get_embedder("openai")
        embedding = embedder.embed([query])[0]

        chunk_repo = ChunkRepo(db)
        results = await chunk_repo.cosine_search(embedding, top_k=top_k)

        expanded_results = []
        for doc, score in results:
            item = {
                "chunk_id": doc["_id"],
                "content": doc.get("content", ""),
                "score": round(score, 4),
                "document_id": doc.get("document_id"),
                "page_num": doc.get("page_num"),
                "source_location": doc.get("source_location"),
                "document_metadata": doc.get("document_metadata"),
            }
            if expand_hops:
                rel_repo = RelationshipRepo(db)
                item["relationships"] = await rel_repo.get_outgoing(doc["_id"])
            expanded_results.append(item)

        return expanded_results
