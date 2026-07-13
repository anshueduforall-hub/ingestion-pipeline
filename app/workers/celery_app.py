from celery import Celery

from app.config import settings

celery_app = Celery(
    "ingestion_pipeline",
    broker=settings.redis_url,
    result_backend=settings.redis_url,
    include=[
        "app.workers.layout_task",
        "app.workers.chunking_task",
        "app.workers.enrichment_task",
        "app.workers.indexing_task",
    ],
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_acks_late=True,
    worker_prefetch_multiplier=1,
)
