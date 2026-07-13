from datetime import datetime, timezone
from uuid import uuid4

from motor.motor_asyncio import AsyncIOMotorDatabase


class ChunkRepo:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["chunks"]

    async def create(self, chunk: dict) -> dict:
        chunk["_id"] = chunk.get("_id", str(uuid4()))
        chunk["created_at"] = chunk.get("created_at", datetime.now(tz=timezone.utc))
        await self.collection.insert_one(chunk)
        return chunk

    async def create_batch(self, chunks: list[dict]) -> list[dict]:
        now = datetime.now(tz=timezone.utc)
        for c in chunks:
            c["_id"] = c.get("_id", str(uuid4()))
            c["created_at"] = c.get("created_at", now)
        await self.collection.insert_many(chunks)
        return chunks

    async def get_by_id(self, chunk_id: str) -> dict | None:
        return await self.collection.find_one({"_id": chunk_id})

    async def get_by_document(self, document_id: str) -> list[dict]:
        cursor = self.collection.find({"document_id": document_id}).sort("sequence_order", 1)
        return await cursor.to_list(length=1000)

    async def cosine_search(self, query_embedding: list[float], top_k: int = 5) -> list[tuple[dict, float]]:
        cursor = self.collection.find({"embedding": {"$exists": True}}, {"embedding": 1, "content": 1, "document_id": 1})
        scored = []
        async for doc in cursor:
            emb = doc.get("embedding", [])
            if not emb:
                continue
            dot = sum(a * b for a, b in zip(query_embedding, emb))
            norm_q = sum(x * x for x in query_embedding) ** 0.5
            norm_d = sum(x * x for x in emb) ** 0.5
            if norm_q and norm_d:
                score = dot / (norm_q * norm_d)
                scored.append((doc, score))
        scored.sort(key=lambda x: x[1], reverse=True)
        return scored[:top_k]
