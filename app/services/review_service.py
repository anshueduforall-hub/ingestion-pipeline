from app.pipeline.stage5_approval.review_workflow import ReviewWorkflow


class ReviewService:
    def __init__(self, workflow: ReviewWorkflow):
        self.workflow = workflow

    async def get_draft(self, job_id: str) -> dict:
        return {"job_id": job_id, "status": "PENDING_REVIEW"}

    async def approve(self, job_id: str) -> dict:
        await self.workflow.approve(job_id)
        return {"job_id": job_id, "status": "APPROVED"}

    async def reject(self, job_id: str, notes: str) -> dict:
        await self.workflow.reject(job_id, notes)
        return {"job_id": job_id, "status": "REJECTED"}
