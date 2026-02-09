"""
Unit tests for the Query Agent.
"""

import pytest
from unittest.mock import patch, MagicMock

from data_intelligence.agents.query import (
    create_query_agent,
    query_agent,
    QUERY_AGENT_INSTRUCTION,
)


class TestQueryAgent:
    """Tests for Query Agent creation and configuration."""

    @pytest.fixture
    def mock_agent_class(self):
        """Mock the ADK Agent class."""
        with patch("data_intelligence.agents.query.Agent") as mock:
            yield mock

    def test_create_query_agent_default(self, mock_agent_class):
        """Test creating query agent with default settings."""
        agent = create_query_agent()
        
        mock_agent_class.assert_called_once()
        call_kwargs = mock_agent_class.call_args[1]
        
        assert call_kwargs["name"] == "query_agent"
        assert "gemini" in call_kwargs["model"]
        assert call_kwargs["instruction"] == QUERY_AGENT_INSTRUCTION
        assert len(call_kwargs["tools"]) == 4

    def test_create_query_agent_custom_model(self, mock_agent_class):
        """Test creating query agent with custom model."""
        agent = create_query_agent(model="gemini-1.5-pro")
        
        call_kwargs = mock_agent_class.call_args[1]
        assert call_kwargs["model"] == "gemini-1.5-pro"

    def test_create_query_agent_custom_name(self, mock_agent_class):
        """Test creating query agent with custom name."""
        agent = create_query_agent(name="custom_query_agent")
        
        call_kwargs = mock_agent_class.call_args[1]
        assert call_kwargs["name"] == "custom_query_agent"

    def test_query_agent_instruction_content(self):
        """Test that instruction contains required elements."""
        assert "Query Agent" in QUERY_AGENT_INSTRUCTION
        assert "text_to_sql" in QUERY_AGENT_INSTRUCTION
        assert "execute_sql" in QUERY_AGENT_INSTRUCTION
        assert "suggest_visualization" in QUERY_AGENT_INSTRUCTION
        assert "explain_query" in QUERY_AGENT_INSTRUCTION

    def test_query_agent_module_export(self, mock_agent_class):
        """Test that query_agent is exported at module level."""
        # The module-level query_agent should be an Agent instance
        # (or mock in test context)
        assert query_agent is not None
