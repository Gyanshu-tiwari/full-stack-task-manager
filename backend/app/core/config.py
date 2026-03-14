"""
Core configuration settings using Pydantic.

Loads environment variables and provides typed configuration.
"""

from typing import List, Optional, Union
from pydantic import field_validator, ValidationInfo
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.

    Uses pydantic-settings for automatic loading and validation.
    """

    # Project info
    PROJECT_NAME: str = "FastAPI Backend"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = "Production-grade FastAPI backend with clean architecture"
    API_V1_STR: str = "/api/v1"

    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    JWT_SECRET: str = "your-jwt-secret-key-change-in-production"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Database
    DATABASE_URL: str

    # Server
    SERVER_NAME: str = "localhost"
    SERVER_HOST: str = "http://localhost"
    DEBUG: bool = True

    # CORS — use plain str so Pydantic doesn't normalise URLs
    # (AnyHttpUrl adds a trailing slash that breaks browser origin matching)
    BACKEND_CORS_ORIGINS: List[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]

    @field_validator("BACKEND_CORS_ORIGINS", mode="before")
    @classmethod
    def assemble_cors_origins(
        cls, v: Union[str, List[str]]
    ) -> Union[List[str], str]:
        """Parse CORS origins from environment variable."""
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        elif isinstance(v, (list, str)):
            return v
        raise ValueError(v)

    # Trusted hosts
    ALLOWED_HOSTS: List[str] = ["localhost", "127.0.0.1"]

    # External APIs
    COINGECKO_API_URL: str = "https://api.coingecko.com/api/v3"

    # Logging
    LOG_LEVEL: str = "INFO"

    class Config:
        """Pydantic configuration."""
        env_file = ".env"
        case_sensitive = True


# Create global settings instance
settings = Settings()