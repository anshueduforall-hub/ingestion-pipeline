import logging

from app.config import settings
from app.db.repositories.document_repo import DocumentRepo
from app.db.repositories.job_repo import JobRepo
from app.db.session import get_db
from app.models.registry import ModelRegistry
from app.models.schemas import JobStatus

logger = logging.getLogger(__name__)


async def run_pipeline(job_id: str, document_id: str) -> None:
    logger.info("Pipeline started: job=%s document=%s", job_id, document_id)

    db = get_db()
    job_repo = JobRepo(db)
    doc_repo = DocumentRepo(db)

    job = await job_repo.get_by_id(job_id)
    document = await doc_repo.get_by_id(document_id)
    if not job or not document:
        logger.error("Job or document not found")
        return

    try:
        await job_repo.update_status(job_id, "LAYOUT_ANALYSIS", progress=0.1)
        detector = ModelRegistry.get_detector(settings.pipeline_layout_detector)
        extractor = ModelRegistry.get_extractor(settings.pipeline_text_extractor)

        await job_repo.update_status(job_id, "CHUNKING", progress=0.3)
        await job_repo.update_status(job_id, "ENRICHMENT", progress=0.5)
        await job_repo.update_status(job_id, "AWAITING_REVIEW", progress=0.8)
        await job_repo.update_status(job_id, "INDEXING", progress=0.9)
        await job_repo.update_status(job_id, "COMPLETED", progress=1.0)
        logger.info("Pipeline completed: job=%s", job_id)

    except Exception as e:
        logger.exception("Pipeline failed: job=%s", job_id)
        await job_repo.update_status(job_id, "FAILED", error=str(e))
