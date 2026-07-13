import uuid

from app.db.repositories.document_repo import DocumentRepo
from app.db.repositories.job_repo import JobRepo
from app.db.session import get_db
from app.models.schemas import JobStatus
from app.pipeline.orchestrator import run_pipeline


class IngestionService:
    async def ingest(self, filename: str, content: bytes, institute_id: str | None = None) -> dict:
        import io
        import pdfplumber

        db = get_db()
        doc_repo = DocumentRepo(db)
        job_repo = JobRepo(db)

        with pdfplumber.open(io.BytesIO(content)) as pdf:
            page_count = len(pdf.pages)

        doc = await doc_repo.create(
            filename=filename,
            page_count=page_count,
            file_size_bytes=len(content),
            institute_id=institute_id or str(uuid.uuid4()),
        )

        job = await job_repo.create(
            document_id=doc["_id"],
            institute_id=doc["institute_id"],
        )

        import asyncio
        asyncio.create_task(run_pipeline(job["_id"], doc["_id"]))

        return {
            "job_id": job["_id"],
            "document_id": doc["_id"],
            "filename": filename,
            "page_count": page_count,
            "status": JobStatus.PENDING.value,
        }
