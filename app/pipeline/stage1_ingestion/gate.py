from app.config import settings


def validate_pdf(filename: str, content: bytes) -> tuple[bool, str]:
    if not filename.lower().endswith(".pdf"):
        return False, "Only PDF files are supported"

    max_bytes = settings.pipeline_max_file_mb * 1024 * 1024
    if len(content) > max_bytes:
        return False, f"File exceeds {settings.pipeline_max_file_mb}MB limit"

    return True, ""
