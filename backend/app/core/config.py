"""
Configuration management using pydantic-settings.
Loads environment variables from .env file and provides type-safe configuration.
"""
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List, Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Project metadata
    PROJECT_NAME: str = "Physical AI & Humanoid Robotics Course Platform"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = "Backend API for Physical AI & Humanoid Robotics Course Platform"

    # Server configuration
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = False

    # CORS configuration
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",      # Docusaurus default
        "http://localhost:3001",      # Docusaurus alternative
        "http://localhost:8080",      # Alternative frontend
        "http://localhost:8000",      # Backend itself
        "https://localhost:3000",     # HTTPS local
        "https://localhost:3001",     # HTTPS local alternative
        "https://yourusername.github.io",  # GitHub Pages deployment
    ]

    # Database configuration
    DATABASE_URL: str = "postgresql+asyncpg://user:password@localhost/course_platform"

    # Authentication
    JWT_SECRET_KEY: str = "your-secret-key-here"  # Should be set via environment
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # OpenAI API
    OPENAI_API_KEY: Optional[str] = None
    OPENAI_MODEL: str = "gpt-4o"

    # Qdrant Vector Database
    QDRANT_URL: Optional[str] = None
    QDRANT_API_KEY: Optional[str] = None
    QDRANT_COLLECTION_NAME: str = "course_content"

    # DeepL Translation API
    DEEPL_API_KEY: Optional[str] = None
    DEEPL_TARGET_LANG: str = "UR"  # Urdu (Roman script)

    # Rate limiting
    RATE_LIMIT_REQUESTS: int = 100
    RATE_LIMIT_WINDOW: int = 3600  # 1 hour in seconds

    # Content chunking (for RAG)
    CHUNK_SIZE: int = 500  # tokens per chunk (as per constitutional mandate)

    # Cache configuration
    REDIS_URL: Optional[str] = "redis://localhost:6379/0"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
    )


settings = Settings()
