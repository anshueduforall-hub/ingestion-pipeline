from fastapi import APIRouter, File, UploadFile, status

from app.models.schemas import UploadResponse
from app.services.ingestion_service import IngestionService

router = APIRouter(prefix="/upload", tags=["Ingestion"])


@router.post("", response_model=UploadResponse, status_code=status.HTTP_202_ACCEPTED)
async def upload_file(file: UploadFile = File(...)):
    content = await file.read()
    service = IngestionService()
    result = await service.ingest(file.filename or "unknown.pdf", content)
    return result
