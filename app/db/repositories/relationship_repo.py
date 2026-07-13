from datetime import datetime, timezone
from uuid import uuid4

from motor.motor_asyncio import AsyncIOMotorDatabase


class RelationshipRepo:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["relationships"]

    async def create(self, source_chunk_id: str, target_chunk_id: str, link_type: str) -> dict:
        rel = {
            "_id": str(uuid4()),
            "source_chunk_id": source_chunk_id,
            "target_chunk_id": target_chunk_id,
            "link_type": link_type,
            "created_at": datetime.now(tz=timezone.utc),
        }
        await self.collection.insert_one(rel)
        return rel

    async def create_batch(self, rels: list[dict]) -> list[dict]:
        now = datetime.now(tz=timezone.utc)
        for r in rels:
            r["_id"] = r.get("_id", str(uuid4()))
            r["created_at"] = r.get("created_at", now)
        await self.collection.insert_many(rels)
        return rels

    async def get_outgoing(self, chunk_id: str) -> list[dict]:
        cursor = self.collection.find({"source_chunk_id": chunk_id})
        return await cursor.to_list(length=100)

    async def hop_expansion(self, chunk_ids: list[str]) -> list[dict]:
        cursor = self.collection.find({"source_chunk_id": {"$in": chunk_ids}})
        return await cursor.to_list(length=500)
