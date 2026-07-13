from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware

from app.config import settings


class FileValidationMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        if request.url.path == "/api/v1/upload" and request.method == "POST":
            content_length = request.headers.get("content-length")
            if content_length and int(content_length) > settings.pipeline_max_file_mb * 1024 * 1024:
                raise HTTPException(status_code=413, detail=f"File exceeds {settings.pipeline_max_file_mb}MB limit")
        response = await call_next(request)
        return response
