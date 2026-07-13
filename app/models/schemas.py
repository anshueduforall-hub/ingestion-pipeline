from datetime import datetime
from enum import Enum

from pydantic import BaseModel


class JobStatus(str, Enum):
    PENDING = "PENDING"
    LAYOUT_ANALYSIS = "LAYOUT_ANALYSIS"
    CHUNKING = "CHUNKING"
    ENRICHMENT = "ENRICHMENT"
    AWAITING_REVIEW = "AWAITING_REVIEW"
    INDEXING = "INDEXING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class ChunkType(str, Enum):
    TEXT = "text"
    THEORY = "theory"
    EXAMPLE = "example"
    TABLE = "table"
    DIAGRAM = "diagram"
    FORMULA = "formula"
    LIST = "list"


class ApprovalStatus(str, Enum):
    PENDING_REVIEW = "PENDING_REVIEW"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"


class LinkType(str, Enum):
    PREREQUISITE = "PREREQUISITE"
    CROSS_REFERENCE = "CROSS_REFERENCE"
    PART_OF = "PART_OF"
    FOLLOWS = "FOLLOWS"


class BoundingBoxSchema(BaseModel):
    x1: float
    y1: float
    x2: float
    y2: float
    label: str
    confidence: float


class ChunkSchema(BaseModel):
    id: str
    content: str
    chunk_type: ChunkType
    token_count: int
    page_num: int
    bbox: BoundingBoxSchema | None = None


class DocumentSchema(BaseModel):
    id: str
    filename: str
    page_count: int
    storage_url: str


class JobSchema(BaseModel):
    id: str
    document_id: str
    status: JobStatus
    progress: float
    created_at: datetime
    updated_at: datetime


class UploadResponse(BaseModel):
    job_id: str
    document_id: str
    filename: str
    page_count: int
    status: JobStatus


class ReviewDraft(BaseModel):
    job_id: str
    chunks: list[ChunkSchema]
    status: ApprovalStatus


class ReviewAction(BaseModel):
    job_id: str
    action: ApprovalStatus
    notes: str | None = None


class SearchQuery(BaseModel):
    query: str
    top_k: int = 5
    expand_hops: bool = True


class SearchResult(BaseModel):
    chunk_id: str
    content: str
    score: float
    document_id: str
    page_num: int
    bbox: BoundingBoxSchema | None = None
    relationships: list[dict] | None = None
