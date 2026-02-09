"""
Unit tests for the Query Tools.
"""

import pytest
from unittest.mock import AsyncMock, patch, MagicMock

from data_intelligence.core.exceptions import ToolError, QueryExecutionError
from data_intelligence.tools.query_tools import (
    text_to_sql,
    execute_sql,
    suggest_visualization,
    explain_query,
    QUERY_TOOLS,
)


class TestQueryTools:
    """Tests for query tool functions."""

    @pytest.fixture
    def mock_query_service(self):
        """Create a mock query service."""
        mock = MagicMock()
        mock.text_to_sql = AsyncMock(return_value={
            "sql": "SELECT * FROM table",
            "dialect": "presto",
            "confidence": 0.9,
            "tables_referenced": ["table"],
            "explanation": "Generated SQL",
        })
        mock.execute_query = AsyncMock(return_value={
            "columns": [{"name": "id", "type": "INTEGER"}],
            "rows": [[1], [2], [3]],
            "row_count": 3,
            "execution_time_ms": 50,
        })
        mock.suggest_visualization = AsyncMock(return_value={
            "chart_type": "bar",
            "config": {"x_axis": "id"},
            "reasoning": "Bar chart recommended",
        })
        mock.explain_query = AsyncMock(return_value={
            "plan": "EXPLAIN SELECT...",
            "estimated_cost": 100,
            "estimated_rows": 1000,
            "stages": [],
        })
        return mock

    @pytest.mark.asyncio
    async def test_text_to_sql_success(self, mock_query_service):
        """Test successful text to SQL conversion."""
        with patch(
            "data_intelligence.tools.query_tools.get_query_service",
            return_value=mock_query_service,
        ):
            result = await text_to_sql(
                natural_language_query="Show all records",
                dialect="presto",
            )
            
            assert result["success"] is True
            assert "data" in result
            assert result["data"]["sql"] == "SELECT * FROM table"

    @pytest.mark.asyncio
    async def test_text_to_sql_empty_query(self):
        """Test text to SQL with empty query raises error."""
        with pytest.raises(ToolError) as exc_info:
            await text_to_sql(natural_language_query="   ")
        
        assert "cannot be empty" in str(exc_info.value)

    @pytest.mark.asyncio
    async def test_execute_sql_success(self, mock_query_service):
        """Test successful SQL execution."""
        with patch(
            "data_intelligence.tools.query_tools.get_query_service",
            return_value=mock_query_service,
        ):
            result = await execute_sql(
                sql_query="SELECT * FROM table",
                limit=100,
            )
            
            assert result["success"] is True
            assert result["data"]["row_count"] == 3

    @pytest.mark.asyncio
    async def test_execute_sql_empty_query(self):
        """Test execute SQL with empty query raises error."""
        with pytest.raises(ToolError) as exc_info:
            await execute_sql(sql_query="")
        
        assert "cannot be empty" in str(exc_info.value)

    @pytest.mark.asyncio
    async def test_execute_sql_error(self, mock_query_service):
        """Test execute SQL handles execution errors."""
        mock_query_service.execute_query = AsyncMock(
            side_effect=Exception("Connection failed")
        )
        
        with patch(
            "data_intelligence.tools.query_tools.get_query_service",
            return_value=mock_query_service,
        ):
            with pytest.raises(QueryExecutionError) as exc_info:
                await execute_sql(sql_query="SELECT * FROM table")
            
            assert "Connection failed" in str(exc_info.value)

    @pytest.mark.asyncio
    async def test_suggest_visualization_success(self, mock_query_service):
        """Test successful visualization suggestion."""
        with patch(
            "data_intelligence.tools.query_tools.get_query_service",
            return_value=mock_query_service,
        ):
            result = await suggest_visualization(
                query_results={"columns": [], "rows": []},
                user_intent="show trends",
            )
            
            assert result["success"] is True
            assert result["data"]["chart_type"] == "bar"

    @pytest.mark.asyncio
    async def test_explain_query_success(self, mock_query_service):
        """Test successful query explain."""
        with patch(
            "data_intelligence.tools.query_tools.get_query_service",
            return_value=mock_query_service,
        ):
            result = await explain_query(sql_query="SELECT * FROM table")
            
            assert result["success"] is True
            assert "plan" in result["data"]

    @pytest.mark.asyncio
    async def test_explain_query_empty(self):
        """Test explain query with empty SQL raises error."""
        with pytest.raises(ToolError) as exc_info:
            await explain_query(sql_query="  ")
        
        assert "cannot be empty" in str(exc_info.value)

    def test_query_tools_list(self):
        """Test QUERY_TOOLS contains all expected tools."""
        assert len(QUERY_TOOLS) == 4
        tool_names = [t.__name__ for t in QUERY_TOOLS]
        assert "text_to_sql" in tool_names
        assert "execute_sql" in tool_names
        assert "suggest_visualization" in tool_names
        assert "explain_query" in tool_names
