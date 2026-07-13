# Ingestion Pipeline

Document ingestion pipeline: upload PDF → layout analysis → chunking → enrichment → teacher approval → indexing (vector + graph).

## Architecture

| Stage | Module | Description |
|---|---|---|
| 1. Ingestion | `pipeline/stage1_ingestion/` | PDF upload, validation (50pg/20MB), S3/R2 storage, job queue |
| 2. Layout | `pipeline/stage2_layout/` | YOLOv8 / LayoutParser detection, bbox merging, diagram vs text classification, text extraction |
| 3. Chunking | `pipeline/stage3_chunking/` | Geometric proximity envelopes → sliding window text splitter |
| 4. Enrichment | `pipeline/stage4_enrichment/` | Ontology tagging (JEE 25 concepts), constraint eval, citation injection |
| 5. Approval | `pipeline/stage5_approval/` | Review draft generation, teacher approval gate (PENDING→APPROVED/REJECTED) |
| 6. Indexing | `pipeline/stage6_indexing/` | Embeddings (OpenAI) → inline in chunks, relationship extraction → graph edges |

## Stack

| Component | Choice |
|---|---|
| API | FastAPI |
| Database | MongoDB 7 (documents, jobs, chunks with inline embeddings, relationships) |
| Vector search | Brute-force cosine similarity on inline embeddings (ChromaDB for scale) |
| Task queue | Celery + Redis |
| Storage | S3 / Cloudflare R2 |
| Models | Swappable via ABCs (YOLOv8, LayoutParser, OpenAI, etc.) |

## Quick Start

```bash
# Install
pip install -e ".[ml,ocr,dev]"

# Copy env config
cp .env.example .env

# Start MongoDB + Redis
docker compose up -d db redis

# Run API
uvicorn app.main:app --reload

# Run tests
pytest
```

## API Endpoints

| Method | Path | Description |
|---|---|---|
| `POST` | `/api/v1/upload` | Upload PDF, returns `job_id` |
| `GET` | `/api/v1/job/{job_id}` | Query job status/progress |
| `GET` | `/api/v1/job` | List recent jobs |
| `GET` | `/api/v1/review/{job_id}` | Get review draft |
| `POST` | `/api/v1/review/{job_id}/approve` | Approve → triggers indexing |
| `POST` | `/api/v1/review/{job_id}/reject` | Reject with notes |
| `POST` | `/api/v1/search` | Hybrid search (cosine + graph hop expansion) |
| `GET` | `/health` | Health check |

## Example Usage

```bash
# Upload a PDF
curl -X POST -F "file=@keph101.pdf" http://localhost:8000/api/v1/upload
# → {"job_id": "...", "status": "PENDING"}

# Check job status
curl http://localhost:8000/api/v1/job/<job_id>
# → {"id": "...", "status": "AWAITING_REVIEW", "progress": 0.8}

# Approve
curl -X POST http://localhost:8000/api/v1/review/<job_id>/approve
```

## Model Abstraction

All model backends are swappable via config. See `app/models/abstractions/` for ABCs and `app/models/registry.py` for registration.

```python
# Change at deploy time via config:
INGESTION_PIPELINE_LAYOUT_DETECTOR=yolov8      # or layoutparser
INGESTION_PIPELINE_TEXT_EXTRACTOR=pdfplumber    # or tesseract
INGESTION_PIPELINE_EMBEDDING_PROVIDER=openai    # or sentence-transformers
INGESTION_PIPELINE_LLM_PROVIDER=openai          # or anthropic, ollama
```

## Environment

Prefix all env vars with `INGESTION_`. Key vars:

| Variable | Default | Description |
|---|---|---|
| `INGESTION_MONGODB_URI` | `mongodb://localhost:27017/ingestion` | MongoDB connection |
| `INGESTION_REDIS_URL` | `redis://localhost:6379/0` | Redis for Celery |
| `INGESTION_OPENAI_API_KEY` | — | OpenAI for embeddings + LLM |
| `INGESTION_S3_BUCKET` | `padaav-uploads` | S3/R2 bucket name |
| `INGESTION_PIPELINE_LAYOUT_DETECTOR` | `yolov8` | Layout detection backend |
