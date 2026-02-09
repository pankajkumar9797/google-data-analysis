"""
Unit tests for the core module - config, exceptions, constants.
"""

import pytest
from unittest.mock import patch

from data_intelligence.core.config import Settings, get_settings
from data_intelligence.core.constants import (
    AgentType,
    ConnectorType,
    ModelType,
    QueryDialect,
    ChartType,
    DEFAULT_QUERY_LIMIT,
)
from data_intelligence.core.exceptions import (
    DataIntelligenceError,
    ToolError,
    ServiceError,
    ConfigurationError,
    ValidationError,
    ClientError,
    QueryExecutionError,
)


class TestSettings:
    """Tests for the Settings configuration class."""

    def test_default_settings(self):
        """Test that Settings can be instantiated with defaults."""
        with patch.dict("os.environ", {}, clear=True):
            settings = Settings()
            assert settings.gcp_location == "us-central1"
            assert settings.default_model == "gemini-2.0-flash"
            assert settings.model_temperature == 0.7
            assert settings.log_level == "INFO"

    def test_settings_from_env(self):
        """Test that Settings loads from environment variables."""
        env_vars = {
            "GCP_PROJECT_ID": "test-project",
            "GCP_LOCATION": "us-east1",
            "DEFAULT_MODEL": "gemini-1.5-pro",
            "LOG_LEVEL": "DEBUG",
        }
        with patch.dict("os.environ", env_vars, clear=True):
            settings = Settings()
            assert settings.gcp_project_id == "test-project"
            assert settings.gcp_location == "us-east1"
            assert settings.default_model == "gemini-1.5-pro"
            assert settings.log_level == "DEBUG"

    def test_get_settings_cached(self):
        """Test that get_settings returns cached instance."""
        get_settings.cache_clear()  # Clear cache for test isolation
        settings1 = get_settings()
        settings2 = get_settings()
        assert settings1 is settings2


class TestConstants:
    """Tests for constants and enums."""

    def test_agent_types(self):
        """Test AgentType enum values."""
        assert AgentType.ORCHESTRATOR.value == "orchestrator"
        assert AgentType.QUERY.value == "query"
        assert len(AgentType) == 9

    def test_connector_types(self):
        """Test ConnectorType enum values."""
        assert ConnectorType.S3.value == "s3"
        assert ConnectorType.POSTGRESQL.value == "postgresql"

    def test_query_dialect(self):
        """Test QueryDialect enum values."""
        assert QueryDialect.PRESTO.value == "presto"
        assert QueryDialect.BIGQUERY.value == "bigquery"

    def test_chart_types(self):
        """Test ChartType enum values."""
        assert ChartType.BAR.value == "bar"
        assert ChartType.LINE.value == "line"

    def test_default_constants(self):
        """Test default constant values."""
        assert DEFAULT_QUERY_LIMIT == 1000


class TestExceptions:
    """Tests for custom exception classes."""

    def test_data_intelligence_error_basic(self):
        """Test basic DataIntelligenceError."""
        error = DataIntelligenceError("Test error")
        assert str(error) == "Test error"
        assert error.message == "Test error"
        assert error.details == {}

    def test_data_intelligence_error_with_details(self):
        """Test DataIntelligenceError with details."""
        error = DataIntelligenceError("Test error", details={"key": "value"})
        assert "Details:" in str(error)
        assert error.details == {"key": "value"}

    def test_tool_error(self):
        """Test ToolError with tool name."""
        error = ToolError("Tool failed", tool_name="execute_sql")
        assert "[execute_sql]" in str(error)
        assert error.tool_name == "execute_sql"

    def test_service_error(self):
        """Test ServiceError with service name."""
        error = ServiceError("Service failed", service_name="QueryService")
        assert error.service_name == "QueryService"

    def test_configuration_error(self):
        """Test ConfigurationError."""
        error = ConfigurationError("Invalid config")
        assert isinstance(error, DataIntelligenceError)

    def test_validation_error(self):
        """Test ValidationError with field."""
        error = ValidationError("Invalid value", field="query")
        assert error.field == "query"

    def test_client_error(self):
        """Test ClientError with status code."""
        error = ClientError("Request failed", status_code=404)
        assert error.status_code == 404

    def test_query_execution_error(self):
        """Test QueryExecutionError with query."""
        error = QueryExecutionError(
            "Query failed",
            query="SELECT * FROM table",
        )
        assert error.query == "SELECT * FROM table"
        assert error.tool_name == "execute_sql"

    def test_exception_hierarchy(self):
        """Test exception inheritance."""
        assert issubclass(ToolError, DataIntelligenceError)
        assert issubclass(ServiceError, DataIntelligenceError)
        assert issubclass(QueryExecutionError, ToolError)
