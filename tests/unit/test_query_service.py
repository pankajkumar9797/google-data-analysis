"""
Unit tests for the Query Service.
"""

import pytest
from unittest.mock import AsyncMock, patch, MagicMock

from data_intelligence.core.constants import ChartType
from data_intelligence.services.query_service import QueryService


class TestQueryService:
    """Tests for QueryService class."""

    @pytest.fixture
    def service(self):
        """Create a QueryService instance for testing."""
        return QueryService()

    @pytest.mark.asyncio
    async def test_text_to_sql_basic(self, service):
        """Test basic text to SQL conversion."""
        result = await service.text_to_sql(
            query="Count all records",
            dialect="presto",
        )
        
        assert "sql" in result
        assert result["dialect"] == "presto"
        assert "confidence" in result
        assert result["confidence"] > 0

    @pytest.mark.asyncio
    async def test_text_to_sql_with_count(self, service):
        """Test text to SQL with count query."""
        result = await service.text_to_sql(
            query="How many items are there?",
            dialect="presto",
        )
        
        assert "COUNT" in result["sql"].upper()

    @pytest.mark.asyncio
    async def test_text_to_sql_with_average(self, service):
        """Test text to SQL with average query."""
        result = await service.text_to_sql(
            query="What is the average value?",
            dialect="presto",
        )
        
        assert "AVG" in result["sql"].upper()

    @pytest.mark.asyncio
    async def test_text_to_sql_with_top(self, service):
        """Test text to SQL with top query."""
        result = await service.text_to_sql(
            query="Show me the top 10 items",
            dialect="presto",
        )
        
        assert "LIMIT" in result["sql"].upper()

    @pytest.mark.asyncio
    async def test_execute_query_count(self, service):
        """Test executing a count query."""
        result = await service.execute_query(
            sql="SELECT COUNT(*) as total FROM table",
            limit=100,
        )
        
        assert "columns" in result
        assert "rows" in result
        assert result["row_count"] == 1
        assert result["columns"][0]["name"] == "total"

    @pytest.mark.asyncio
    async def test_execute_query_avg(self, service):
        """Test executing an average query."""
        result = await service.execute_query(
            sql="SELECT AVG(value) as average FROM table",
            limit=100,
        )
        
        assert result["columns"][0]["name"] == "average"
        assert result["row_count"] == 1

    @pytest.mark.asyncio
    async def test_execute_query_select(self, service):
        """Test executing a select query."""
        result = await service.execute_query(
            sql="SELECT * FROM table",
            limit=5,
        )
        
        assert len(result["rows"]) <= 5
        assert "execution_time_ms" in result

    @pytest.mark.asyncio
    async def test_suggest_visualization_single_row(self, service):
        """Test visualization suggestion for single row result."""
        results = {
            "columns": [{"name": "count", "type": "BIGINT"}],
            "rows": [[1000]],
            "row_count": 1,
        }
        
        suggestion = await service.suggest_visualization(results=results)
        
        assert suggestion["chart_type"] == ChartType.TABLE.value

    @pytest.mark.asyncio
    async def test_suggest_visualization_few_rows(self, service):
        """Test visualization suggestion for few rows."""
        results = {
            "columns": [
                {"name": "category", "type": "VARCHAR"},
                {"name": "count", "type": "BIGINT"},
            ],
            "rows": [["A", 10], ["B", 20], ["C", 30]],
            "row_count": 3,
        }
        
        suggestion = await service.suggest_visualization(results=results)
        
        assert suggestion["chart_type"] == ChartType.BAR.value

    @pytest.mark.asyncio
    async def test_suggest_visualization_time_series(self, service):
        """Test visualization suggestion for time series."""
        results = {
            "columns": [
                {"name": "date", "type": "TIMESTAMP"},
                {"name": "value", "type": "DOUBLE"},
            ],
            "rows": [[f"2024-01-{i:02d}", i * 10] for i in range(1, 15)],
            "row_count": 14,
        }
        
        suggestion = await service.suggest_visualization(results=results)
        
        assert suggestion["chart_type"] == ChartType.LINE.value

    @pytest.mark.asyncio
    async def test_explain_query(self, service):
        """Test query explain functionality."""
        result = await service.explain_query(
            sql="SELECT * FROM table WHERE id > 100"
        )
        
        assert "plan" in result
        assert "estimated_cost" in result
        assert "stages" in result
        assert len(result["stages"]) > 0

    def test_determine_chart_type_single_row(self, service):
        """Test chart type determination for single row."""
        chart = service._determine_chart_type(
            columns=[{"name": "total", "type": "BIGINT"}],
            row_count=1,
            intent=None,
        )
        assert chart == ChartType.TABLE

    def test_determine_chart_type_bar(self, service):
        """Test chart type determination for bar chart."""
        chart = service._determine_chart_type(
            columns=[
                {"name": "name", "type": "VARCHAR"},
                {"name": "value", "type": "DOUBLE"},
            ],
            row_count=5,
            intent=None,
        )
        assert chart == ChartType.BAR

    def test_get_chart_config_bar(self, service):
        """Test chart config for bar chart."""
        config = service._get_chart_config(
            chart_type=ChartType.BAR,
            columns=[
                {"name": "category"},
                {"name": "value"},
            ],
        )
        assert config["x_axis"] == "category"
        assert config["y_axis"] == "value"
