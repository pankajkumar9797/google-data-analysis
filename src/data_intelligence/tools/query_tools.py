"""
Query Tools
===========

ADK tools for the Query Agent - text-to-SQL, query execution, and visualization.
"""

import logging
from typing import Any

from data_intelligence.core.config import get_settings
from data_intelligence.core.exceptions import ToolError, QueryExecutionError
from data_intelligence.services.query_service import QueryService
from data_intelligence.tools.base import tool_wrapper, format_tool_result

logger = logging.getLogger(__name__)

# Initialize the query service (singleton pattern for tools)
_query_service: QueryService | None = None


def get_query_service() -> QueryService:
    """Get or create the query service instance."""
    global _query_service
    if _query_service is None:
        _query_service = QueryService()
    return _query_service


@tool_wrapper("text_to_sql")
async def text_to_sql(
    natural_language_query: str,
    schema_context: str | None = None,
    dialect: str = "presto",
) -> dict[str, Any]:
    """Convert a natural language query to SQL.
    
    Args:
        natural_language_query: The user's question in natural language.
        schema_context: Optional schema information for better SQL generation.
        dialect: SQL dialect to use (presto, trino, bigquery, postgresql).
        
    Returns:
        Dictionary containing the generated SQL query and metadata.
    """
    if not natural_language_query.strip():
        raise ToolError(
            message="Natural language query cannot be empty",
            tool_name="text_to_sql",
        )
    
    service = get_query_service()
    result = await service.text_to_sql(
        query=natural_language_query,
        schema_context=schema_context,
        dialect=dialect,
    )
    
    return format_tool_result(
        data=result,
        message=f"Generated SQL query for: {natural_language_query[:50]}...",
    )


@tool_wrapper("execute_sql")
async def execute_sql(
    sql_query: str,
    limit: int | None = None,
    timeout_seconds: int | None = None,
) -> dict[str, Any]:
    """Execute a SQL query against the query engine.
    
    Args:
        sql_query: The SQL query to execute.
        limit: Optional row limit (default: 1000).
        timeout_seconds: Optional query timeout (default: 300).
        
    Returns:
        Dictionary containing query results with columns and rows.
    """
    if not sql_query.strip():
        raise ToolError(
            message="SQL query cannot be empty",
            tool_name="execute_sql",
        )
    
    settings = get_settings()
    limit = limit or 1000
    timeout_seconds = timeout_seconds or 300
    
    service = get_query_service()
    
    try:
        result = await service.execute_query(
            sql=sql_query,
            limit=limit,
            timeout_seconds=timeout_seconds,
        )
    except Exception as e:
        raise QueryExecutionError(
            message=f"Query execution failed: {e}",
            query=sql_query,
            details={"limit": limit, "timeout": timeout_seconds},
        ) from e
    
    return format_tool_result(
        data=result,
        message=f"Query returned {result.get('row_count', 0)} rows",
    )


@tool_wrapper("suggest_visualization")
async def suggest_visualization(
    query_results: dict[str, Any],
    user_intent: str | None = None,
) -> dict[str, Any]:
    """Suggest the best visualization for query results.
    
    Args:
        query_results: The query results to visualize.
        user_intent: Optional user intent or preference for visualization.
        
    Returns:
        Dictionary with chart type recommendation and configuration.
    """
    service = get_query_service()
    result = await service.suggest_visualization(
        results=query_results,
        intent=user_intent,
    )
    
    return format_tool_result(
        data=result,
        message=f"Recommended visualization: {result.get('chart_type', 'table')}",
    )


@tool_wrapper("explain_query")
async def explain_query(sql_query: str) -> dict[str, Any]:
    """Get the execution plan for a SQL query.
    
    Args:
        sql_query: The SQL query to explain.
        
    Returns:
        Dictionary containing the query execution plan.
    """
    if not sql_query.strip():
        raise ToolError(
            message="SQL query cannot be empty",
            tool_name="explain_query",
        )
    
    service = get_query_service()
    result = await service.explain_query(sql=sql_query)
    
    return format_tool_result(
        data=result,
        message="Query execution plan generated",
    )


# Export tools for ADK agent registration
QUERY_TOOLS = [
    text_to_sql,
    execute_sql,
    suggest_visualization,
    explain_query,
]
