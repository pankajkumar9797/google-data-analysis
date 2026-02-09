"""
Exceptions
==========

Custom exception classes for the Data Intelligence Platform.
"""


class DataIntelligenceError(Exception):
    """Base exception for all Data Intelligence Platform errors."""

    def __init__(self, message: str, details: dict | None = None):
        self.message = message
        self.details = details or {}
        super().__init__(self.message)

    def __str__(self) -> str:
        if self.details:
            return f"{self.message} | Details: {self.details}"
        return self.message


class ToolError(DataIntelligenceError):
    """Exception raised when a tool execution fails.
    
    This is the primary exception type that agents will encounter
    when tool calls fail.
    """

    def __init__(
        self,
        message: str,
        tool_name: str | None = None,
        details: dict | None = None,
    ):
        self.tool_name = tool_name
        super().__init__(message, details)

    def __str__(self) -> str:
        if self.tool_name:
            return f"[{self.tool_name}] {self.message}"
        return super().__str__()


class ServiceError(DataIntelligenceError):
    """Exception raised when a service operation fails."""

    def __init__(
        self,
        message: str,
        service_name: str | None = None,
        details: dict | None = None,
    ):
        self.service_name = service_name
        super().__init__(message, details)


class ConfigurationError(DataIntelligenceError):
    """Exception raised for configuration-related errors."""

    pass


class ValidationError(DataIntelligenceError):
    """Exception raised for validation failures."""

    def __init__(
        self,
        message: str,
        field: str | None = None,
        details: dict | None = None,
    ):
        self.field = field
        super().__init__(message, details)


class ClientError(DataIntelligenceError):
    """Exception raised when an external client call fails."""

    def __init__(
        self,
        message: str,
        status_code: int | None = None,
        details: dict | None = None,
    ):
        self.status_code = status_code
        super().__init__(message, details)


class QueryExecutionError(ToolError):
    """Exception raised when SQL query execution fails."""

    def __init__(
        self,
        message: str,
        query: str | None = None,
        details: dict | None = None,
    ):
        self.query = query
        super().__init__(message, tool_name="execute_sql", details=details)
