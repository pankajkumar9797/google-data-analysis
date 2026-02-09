"""
Configuration
=============

Application configuration management using Pydantic Settings.
"""

from functools import lru_cache
from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # GCP Configuration
    gcp_project_id: str = Field(default="", description="GCP Project ID")
    gcp_location: str = Field(default="us-central1", description="GCP Region")
    gemini_api_key: Optional[str] = Field(default=None, description="Gemini API Key")

    # Model Configuration
    default_model: str = Field(
        default="gemini-2.0-flash",
        description="Default LLM model for agents",
    )
    model_temperature: float = Field(default=0.7, ge=0.0, le=2.0)
    model_max_tokens: int = Field(default=8192, ge=1)

    # Platform Service URLs
    ingestion_api_url: str = Field(
        default="http://localhost:8081/api/v1",
        description="Ingestion API URL",
    )
    catalog_api_url: str = Field(
        default="http://localhost:8082/api/v1",
        description="Catalog API URL",
    )
    query_engine_url: str = Field(
        default="http://localhost:8080/v1/query",
        description="Query Engine (Presto/Trino) URL",
    )
    model_registry_url: str = Field(
        default="http://localhost:8083/api/v1",
        description="Model Registry URL",
    )

    # Database
    database_url: Optional[str] = Field(
        default=None,
        description="PostgreSQL connection string",
    )

    # Redis
    redis_url: str = Field(
        default="redis://localhost:6379/0",
        description="Redis connection URL",
    )

    # Kafka
    kafka_bootstrap_servers: str = Field(
        default="localhost:9092",
        description="Kafka bootstrap servers",
    )

    # Observability
    log_level: str = Field(default="INFO", description="Logging level")
    jaeger_endpoint: Optional[str] = Field(
        default=None,
        description="Jaeger tracing endpoint",
    )

    # Feature Flags
    enable_text_to_sql: bool = Field(default=True)
    enable_pii_detection: bool = Field(default=True)
    enable_model_deployment: bool = Field(default=True)


@lru_cache
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
