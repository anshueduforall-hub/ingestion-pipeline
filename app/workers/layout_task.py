from app.workers.celery_app import celery_app


@celery_app.task(bind=True)
def layout_task(self, job_id: str, document_id: str):
    return {"job_id": job_id, "stage": "layout", "status": "completed"}
