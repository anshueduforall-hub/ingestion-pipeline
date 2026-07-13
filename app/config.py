from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "ingestion-pipeline"
    debug: bool = False

    mongodb_uri: str = "mongodb://localhost:27017/ingestion"
    mongodb_db_name: str = "ingestion"

    redis_url: str = "redis://localhost:6379/0"

    storage_backend: str = "s3"
    s3_endpoint_url: str | None = None
    s3_region: str = "auto"
    s3_bucket: str = "padaav-uploads"
    s3_access_key_id: str = ""
    s3_secret_access_key: str = ""

    pipeline_layout_detector: str = "yolov8"
    pipeline_layout_weights: str = "models_cache/yolov8n-doclaynet.pt"
    pipeline_text_extractor: str = "pdfplumber"
    pipeline_embedding_provider: str = "openai"
    pipeline_embedding_model: str = "text-embedding-3-small"
    pipeline_llm_provider: str = "openai"
    pipeline_llm_model: str = "gpt-4o"
    pipeline_confidence_threshold: float = 0.4
    pipeline_chunk_token_limit: int = 512
    pipeline_chunk_overlap: int = 64
    pipeline_max_pages: int = 50
    pipeline_max_file_mb: int = 20

    openai_api_key: str = ""

    auth_secret_key: str = "change-me-in-production"
    auth_algorithm: str = "HS256"
    auth_token_expire_minutes: int = 1440

    model_config = {"env_prefix": "INGESTION_", "env_file": ".env"}


settings = Settings()
