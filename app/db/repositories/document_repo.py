from datetime import datetime, timezone
from uuid import uuid4

from motor.motor_asyncio import AsyncIOMotorDatabase


class DocumentRepo:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["documents"]

    async def create(self, filename: str, page_count: int, file_size_bytes: int, institute_id: str | None = None) -> dict:
        doc = {
            "_id": str(uuid4()),
            "institute_id": institute_id or str(uuid4()),
            "filename": filename,
            "storage_url": "",
            "page_count": page_count,
            "file_size_bytes": file_size_bytes,
            "created_at": datetime.now(tz=timezone.utc),
        }
        await self.collection.insert_one(doc)
        return doc

    async def get_by_id(self, doc_id: str) -> dict | None:
        return await self.collection.find_one({"_id": doc_id})

    async def get_by_institute(self, institute_id: str) -> list[dict]:
        cursor = self.collection.find({"institute_id": institute_id}).sort("created_at", -1)
        return await cursor.to_list(length=100)
