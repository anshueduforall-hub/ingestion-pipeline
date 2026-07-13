from fastapi import APIRouter

from app.models.schemas import SearchQuery, SearchResult
from app.services.retrieval_service import RetrievalService

router = APIRouter(prefix="/search", tags=["Retrieval"])


@router.post("")
async def search(body: SearchQuery):
    service = RetrievalService()
    results = await service.search(body.query, top_k=body.top_k, expand_hops=body.expand_hops)
    return {"results": results}
