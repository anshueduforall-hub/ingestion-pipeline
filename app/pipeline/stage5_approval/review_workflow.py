from app.models.schemas import ApprovalStatus


class ReviewWorkflow:
    def __init__(self, job_repo=None):
        self.job_repo = job_repo

    def can_transition(self, current: ApprovalStatus, target: ApprovalStatus) -> bool:
        allowed = {
            ApprovalStatus.PENDING_REVIEW: {ApprovalStatus.APPROVED, ApprovalStatus.REJECTED},
        }
        return target in allowed.get(current, set())

    async def approve(self, job_id: str) -> None:
        await self.job_repo.update_status(job_id, "INDEXING", progress=0.85)

    async def reject(self, job_id: str, notes: str) -> None:
        pass
