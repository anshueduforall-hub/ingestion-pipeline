from app.models.schemas import ApprovalStatus


class DraftGenerator:
    def __init__(self, chunk_repo=None):
        self.chunk_repo = chunk_repo

    async def generate(self, job_id: str, chunks: list) -> dict:
        return {
            "job_id": job_id,
            "chunk_count": len(chunks),
            "status": ApprovalStatus.PENDING_REVIEW,
            "chunks": [
                {
                    "id": c.id,
                    "content_preview": c.content[:200],
                    "type": c.chunk_type.value,
                    "page": c.page_num,
                }
                for c in chunks
            ],
        }
