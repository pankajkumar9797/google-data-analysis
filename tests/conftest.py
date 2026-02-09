"""
Pytest configuration and fixtures for the Data Intelligence Platform tests.
"""

import os
import sys
from pathlib import Path

import pytest

# Add src to path for imports
src_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_path))


@pytest.fixture(autouse=True)
def reset_settings_cache():
    """Reset the settings cache before each test."""
    from data_intelligence.core.config import get_settings
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


@pytest.fixture
def mock_env_vars():
    """Provide a fixture for setting environment variables."""
    original = os.environ.copy()
    
    def _set_env(**kwargs):
        for key, value in kwargs.items():
            os.environ[key.upper()] = value
    
    yield _set_env
    
    os.environ.clear()
    os.environ.update(original)


@pytest.fixture
def sample_query_results():
    """Provide sample query results for testing."""
    return {
        "columns": [
            {"name": "id", "type": "INTEGER"},
            {"name": "name", "type": "VARCHAR"},
            {"name": "value", "type": "DOUBLE"},
        ],
        "rows": [
            [1, "item_1", 10.5],
            [2, "item_2", 20.5],
            [3, "item_3", 30.5],
        ],
        "row_count": 3,
        "execution_time_ms": 45,
    }


@pytest.fixture
def sample_schema_context():
    """Provide sample schema context for text-to-SQL tests."""
    return """
    Table: products
    Columns:
      - id: INTEGER (Primary Key)
      - name: VARCHAR(255)
      - price: DECIMAL(10, 2)
      - category: VARCHAR(100)
      - created_at: TIMESTAMP
    
    Table: orders
    Columns:
      - id: INTEGER (Primary Key)
      - product_id: INTEGER (Foreign Key -> products.id)
      - quantity: INTEGER
      - total: DECIMAL(10, 2)
      - order_date: TIMESTAMP
    """
