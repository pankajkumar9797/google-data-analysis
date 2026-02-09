"""
Constants
=========

Application constants and enums.
"""

from enum import Enum


class AgentType(str, Enum):
    """Types of agents in the platform."""

    ORCHESTRATOR = "orchestrator"
    INGESTION = "ingestion"
    CATALOG = "catalog"
    QUERY = "query"
    MLOPS = "mlops"
    GOVERNANCE = "governance"
    ETL_PIPELINE = "etl_pipeline"
    BATCH_PROCESSOR = "batch_processor"
    QUALITY_MONITOR = "quality_monitor"


class ConnectorType(str, Enum):
    """Supported data source connector types."""

    S3 = "s3"
    GCS = "gcs"
    AZURE_BLOB = "azure_blob"
    POSTGRESQL = "postgresql"
    MYSQL = "mysql"
    MONGODB = "mongodb"
    REST_API = "rest_api"
    KAFKA = "kafka"
    CSV = "csv"
    PARQUET = "parquet"


class ModelType(str, Enum):
    """Supported ML model types."""

    XGBOOST = "xgboost"
    LIGHTGBM = "lightgbm"
    LINEAR = "linear"
    RANDOM_FOREST = "random_forest"
    NEURAL_NETWORK = "neural_network"
    CUSTOM = "custom"


class QueryDialect(str, Enum):
    """SQL query dialects."""

    PRESTO = "presto"
    TRINO = "trino"
    BIGQUERY = "bigquery"
    POSTGRESQL = "postgresql"
    SPARK = "spark"


class ChartType(str, Enum):
    """Supported chart types for visualizations."""

    BAR = "bar"
    LINE = "line"
    PIE = "pie"
    SCATTER = "scatter"
    HEATMAP = "heatmap"
    TABLE = "table"


class ComplianceRegulation(str, Enum):
    """Supported compliance regulations."""

    GDPR = "gdpr"
    CCPA = "ccpa"
    HIPAA = "hipaa"
    SOX = "sox"


# Default values
DEFAULT_QUERY_LIMIT = 1000
DEFAULT_QUERY_TIMEOUT_SECONDS = 300
MAX_QUERY_RESULT_ROWS = 10000

# Agent model defaults
DEFAULT_LLM_MODEL = "gemini-2.0-flash"
DEFAULT_TEMPERATURE = 0.7
DEFAULT_MAX_TOKENS = 8192
