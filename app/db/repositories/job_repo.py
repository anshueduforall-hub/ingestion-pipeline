from datetime import datetime, timezone
from uuid import uuid4

from motor.motor_asyncio import AsyncIOMotorDatabase


class JobRepo:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["jobs"]

    async def create(self, document_id: str, institute_id: str) -> dict:
        job = {
            "_id": str(uuid4()),
            "document_id": document_id,
            "institute_id": institute_id,
            "status": "PENDING",
            "progress": 0.0,
            "error_message": None,
            "created_at": datetime.now(tz=timezone.utc),
            "updated_at": datetime.now(tz=timezone.utc),
        }
        await self.collection.insert_one(job)
        return job

    async def get_by_id(self, job_id: str) -> dict | None:
        return await self.collection.find_one({"_id": job_id})

    async def update_status(self, job_id: str, status: str, progress: float | None = None, error: str | None = None) -> None:
        update = {"status": status, "updated_at": datetime.now(tz=timezone.utc)}
        if progress is not None:
            update["progress"] = progress
        if error is not None:
            update["error_message"] = error
        await self.collection.update_one({"_id": job_id}, {"$set": update})
