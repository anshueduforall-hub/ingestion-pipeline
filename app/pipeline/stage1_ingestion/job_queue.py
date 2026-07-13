from app.db.repositories.job_repo import JobRepo
from app.models.registry import ModelRegistry


class JobQueue:
    def __init__(self, job_repo: JobRepo, storage_backend=None):
        self.job_repo = job_repo
        self.storage = storage_backend

    async def enqueue(self, document_id: str, file_data: bytes, filename: str):
        if self.storage:
            url = await self.storage.upload(f"raw/{document_id}/{filename}", file_data)
        return {"document_id": document_id, "status": "queued"}
