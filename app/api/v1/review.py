from fastapi import APIRouter

from app.models.schemas import ReviewAction, ReviewDraft
from app.services.review_service import ReviewService
from app.pipeline.stage5_approval.review_workflow import ReviewWorkflow

router = APIRouter(prefix="/review", tags=["Review"])


@router.get("/{job_id}")
async def get_draft(job_id: str):
    service = ReviewService(ReviewWorkflow())
    return await service.get_draft(job_id)


@router.post("/{job_id}/approve")
async def approve(job_id: str):
    service = ReviewService(ReviewWorkflow())
    return await service.approve(job_id)


@router.post("/{job_id}/reject")
async def reject(job_id: str, body: ReviewAction):
    service = ReviewService(ReviewWorkflow())
    return await service.reject(job_id, body.notes or "")
