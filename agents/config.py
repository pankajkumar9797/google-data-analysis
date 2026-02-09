"""
Data Intelligence Platform - ADK Configuration
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class AgentConfig:
    """Configuration for ADK agents."""
    
    # Model settings
    model_name: str = "gemini-2.0-flash"
    temperature: float = 0.7
    max_tokens: int = 8192
    
    # Platform API endpoints
    ingestion_api_url: str = "http://ingestion-api:8080/api/v1"
    catalog_api_url: str = "http://catalog-api:8080/api/v1"
    query_engine_url: str = "http://presto:8080/v1/query"
    model_registry_url: str = "http://model-registry:8080/api/v1"
    audit_logger_url: str = "http://audit-logger:8080/api/v1"
    
    # Authentication
    oauth_provider_url: str = "http://keycloak:8080/auth"
    jwt_secret: Optional[str] = None
    
    # Vertex AI settings
    project_id: str = "your-gcp-project-id"
    location: str = "us-central1"
    agent_engine_endpoint: Optional[str] = None
    
    # Feature flags
    enable_text_to_sql: bool = True
    enable_pii_detection: bool = True
    enable_model_deployment: bool = True
    
    # Rate limiting
    max_requests_per_minute: int = 60
    max_tokens_per_minute: int = 100000


@dataclass  
class ObservabilityConfig:
    """Configuration for observability."""
    
    # Tracing
    jaeger_endpoint: str = "http://jaeger:14268/api/traces"
    trace_sample_rate: float = 0.1
    
    # Metrics
    prometheus_port: int = 9090
    metrics_prefix: str = "adk_agent"
    
    # Logging
    log_level: str = "INFO"
    log_format: str = "json"
    elasticsearch_url: str = "http://elasticsearch:9200"


def load_config() -> AgentConfig:
    """Load configuration from environment or config files."""
    import os
    
    return AgentConfig(
        project_id=os.getenv("GCP_PROJECT_ID", "your-gcp-project-id"),
        location=os.getenv("GCP_LOCATION", "us-central1"),
        ingestion_api_url=os.getenv("INGESTION_API_URL", "http://ingestion-api:8080/api/v1"),
        catalog_api_url=os.getenv("CATALOG_API_URL", "http://catalog-api:8080/api/v1"),
        query_engine_url=os.getenv("QUERY_ENGINE_URL", "http://presto:8080/v1/query"),
        model_registry_url=os.getenv("MODEL_REGISTRY_URL", "http://model-registry:8080/api/v1"),
        audit_logger_url=os.getenv("AUDIT_LOGGER_URL", "http://audit-logger:8080/api/v1"),
    )
