try:
    from pydantic_settings import BaseSettings
except ImportError:
    from pydantic import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # OpenRouter API Configuration
    openrouter_api_key: str
    openrouter_model: str = "openai/gpt-4o"  # Default model

    # Qdrant Configuration
    qdrant_api_key: Optional[str] = None
    qdrant_url: str = "http://localhost:6333"  # Default local URL
    qdrant_collection_name: str = "book_embeddings"

    # Application Configuration
    debug: bool = False
    log_level: str = "info"

    # Embedding model (via OpenRouter)
    embedding_model: str = "text-embedding-ada-002"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()