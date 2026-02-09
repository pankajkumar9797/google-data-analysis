"""
Query Service
=============

Business logic for query operations - text-to-SQL, execution, and visualization.
"""

import logging
from typing import Any

from data_intelligence.core.config import Settings, get_settings
from data_intelligence.core.constants import (
    ChartType,
    QueryDialect,
    DEFAULT_QUERY_LIMIT,
    DEFAULT_QUERY_TIMEOUT_SECONDS,
)
from data_intelligence.core.exceptions import ServiceError

logger = logging.getLogger(__name__)


class QueryService:
    """Service for handling query operations.
    
    This service orchestrates text-to-SQL conversion, query execution,
    and visualization suggestions.
    """

    def __init__(self, settings: Settings | None = None):
        """Initialize the query service.
        
        Args:
            settings: Optional settings override.
        """
        self._settings = settings or get_settings()
        self._query_engine_url = self._settings.query_engine_url
        logger.info(f"QueryService initialized with engine: {self._query_engine_url}")

    async def text_to_sql(
        self,
        query: str,
        schema_context: str | None = None,
        dialect: str = "presto",
    ) -> dict[str, Any]:
        """Convert natural language to SQL.
        
        In a production implementation, this would use an LLM to generate SQL.
        For the PoC, we return a mock response.
        
        Args:
            query: Natural language query.
            schema_context: Schema information for context.
            dialect: Target SQL dialect.
            
        Returns:
            Dictionary with generated SQL and metadata.
        """
        logger.info(f"Converting to SQL: {query[:100]}...")
        
        # Mock implementation for PoC
        # In production, this calls the LLM with schema context
        mock_sql = self._generate_mock_sql(query, dialect)
        
        return {
            "sql": mock_sql,
            "dialect": dialect,
            "confidence": 0.85,
            "tables_referenced": ["sample_table"],
            "explanation": f"Generated SQL for: {query}",
        }

    async def execute_query(
        self,
        sql: str,
        limit: int = DEFAULT_QUERY_LIMIT,
        timeout_seconds: int = DEFAULT_QUERY_TIMEOUT_SECONDS,
    ) -> dict[str, Any]:
        """Execute a SQL query against the query engine.
        
        In production, this would connect to Presto/Trino.
        For the PoC, we return mock results.
        
        Args:
            sql: SQL query to execute.
            limit: Maximum rows to return.
            timeout_seconds: Query timeout.
            
        Returns:
            Dictionary with columns, rows, and metadata.
        """
        logger.info(f"Executing SQL (limit={limit}): {sql[:100]}...")
        
        # Mock implementation for PoC
        # In production, this calls the query engine client
        mock_results = self._generate_mock_results(sql, limit)
        
        return mock_results

    async def suggest_visualization(
        self,
        results: dict[str, Any],
        intent: str | None = None,
    ) -> dict[str, Any]:
        """Suggest visualization for query results.
        
        Args:
            results: Query results data.
            intent: Optional user intent.
            
        Returns:
            Visualization recommendation.
        """
        columns = results.get("columns", [])
        row_count = results.get("row_count", 0)
        
        # Simple heuristic-based suggestions
        chart_type = self._determine_chart_type(columns, row_count, intent)
        
        return {
            "chart_type": chart_type.value,
            "config": self._get_chart_config(chart_type, columns),
            "reasoning": f"Selected {chart_type.value} based on data structure",
        }

    async def explain_query(self, sql: str) -> dict[str, Any]:
        """Get execution plan for a query.
        
        Args:
            sql: SQL query to explain.
            
        Returns:
            Query execution plan.
        """
        logger.info(f"Explaining query: {sql[:100]}...")
        
        # Mock implementation
        return {
            "plan": f"EXPLAIN {sql}",
            "estimated_cost": 100,
            "estimated_rows": 1000,
            "stages": [
                {"name": "TableScan", "output_rows": 10000},
                {"name": "Filter", "output_rows": 1000},
                {"name": "Project", "output_rows": 1000},
            ],
        }

    def _generate_mock_sql(self, query: str, dialect: str) -> str:
        """Generate mock SQL for testing."""
        # Simple keyword-based mock generation
        query_lower = query.lower()
        
        if "count" in query_lower:
            return "SELECT COUNT(*) as total FROM sample_table"
        elif "average" in query_lower or "avg" in query_lower:
            return "SELECT AVG(value) as average FROM sample_table"
        elif "top" in query_lower:
            return "SELECT * FROM sample_table ORDER BY value DESC LIMIT 10"
        else:
            return "SELECT * FROM sample_table LIMIT 100"

    def _generate_mock_results(self, sql: str, limit: int) -> dict[str, Any]:
        """Generate mock query results for testing."""
        # Generate sample data based on SQL
        if "COUNT" in sql.upper():
            return {
                "columns": [{"name": "total", "type": "BIGINT"}],
                "rows": [[1500]],
                "row_count": 1,
                "execution_time_ms": 45,
            }
        elif "AVG" in sql.upper():
            return {
                "columns": [{"name": "average", "type": "DOUBLE"}],
                "rows": [[42.5]],
                "row_count": 1,
                "execution_time_ms": 52,
            }
        else:
            # Return sample rows
            sample_rows = [
                [i, f"item_{i}", i * 10.5]
                for i in range(1, min(limit, 5) + 1)
            ]
            return {
                "columns": [
                    {"name": "id", "type": "INTEGER"},
                    {"name": "name", "type": "VARCHAR"},
                    {"name": "value", "type": "DOUBLE"},
                ],
                "rows": sample_rows,
                "row_count": len(sample_rows),
                "execution_time_ms": 123,
            }

    def _determine_chart_type(
        self,
        columns: list[dict],
        row_count: int,
        intent: str | None,
    ) -> ChartType:
        """Determine best chart type based on data."""
        if row_count == 1:
            return ChartType.TABLE
        elif row_count <= 10:
            return ChartType.BAR
        elif any(col.get("type") == "TIMESTAMP" for col in columns):
            return ChartType.LINE
        else:
            return ChartType.TABLE

    def _get_chart_config(
        self,
        chart_type: ChartType,
        columns: list[dict],
    ) -> dict[str, Any]:
        """Get chart configuration."""
        col_names = [c.get("name", "") for c in columns]
        
        if chart_type == ChartType.BAR:
            return {
                "x_axis": col_names[0] if col_names else None,
                "y_axis": col_names[-1] if len(col_names) > 1 else None,
            }
        elif chart_type == ChartType.LINE:
            return {
                "x_axis": col_names[0] if col_names else None,
                "y_axis": col_names[-1] if len(col_names) > 1 else None,
            }
        else:
            return {"columns": col_names}
