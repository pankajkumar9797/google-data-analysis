"""
Query Agent
===========

ADK Agent for natural language data querying and visualization.
"""

from typing import TYPE_CHECKING, Any

from data_intelligence.core.config import get_settings
from data_intelligence.core.constants import DEFAULT_LLM_MODEL
from data_intelligence.tools.query_tools import QUERY_TOOLS

# Conditional import for ADK - allows testing without google-adk installed
try:
    from google.adk import Agent
except ImportError:
    Agent = None  # type: ignore

# Query Agent system instruction
QUERY_AGENT_INSTRUCTION = """You are the Query Agent for the Data Intelligence Platform.

Your primary responsibilities:
1. Convert natural language questions into SQL queries
2. Execute queries against the data warehouse
3. Suggest appropriate visualizations for results
4. Explain query execution plans when asked

Guidelines:
- Always validate user queries before generating SQL
- Use the schema context when available for accurate SQL generation
- Apply appropriate LIMIT clauses to prevent runaway queries
- Suggest visualizations that best represent the data
- Explain complex queries in simple terms

Available tools:
- text_to_sql: Convert natural language to SQL
- execute_sql: Run SQL queries
- suggest_visualization: Recommend charts for results
- explain_query: Get query execution plans

When a user asks a question:
1. First use text_to_sql to generate the SQL
2. Execute the SQL with execute_sql
3. If results are tabular, use suggest_visualization
4. Present results clearly with the visualization recommendation
"""


def create_query_agent(
    model: str | None = None,
    name: str = "query_agent",
) -> Any:
    """Create and configure the Query Agent.
    
    Args:
        model: Optional model override (default: gemini-2.0-flash).
        name: Agent name for identification.
        
    Returns:
        Configured ADK Agent instance.
        
    Raises:
        ImportError: If google-adk is not installed.
    """
    if Agent is None:
        raise ImportError(
            "google-adk is not installed. "
            "Install it with: pip install google-adk"
        )
    
    settings = get_settings()
    model_name = model or settings.default_model or DEFAULT_LLM_MODEL
    
    agent = Agent(
        name=name,
        model=model_name,
        instruction=QUERY_AGENT_INSTRUCTION,
        tools=QUERY_TOOLS,
    )
    
    return agent


# Lazy agent creation - only create when accessed in production
def _get_query_agent() -> Any:
    """Get the query agent instance (lazy initialization)."""
    return create_query_agent()


# For backward compatibility - will raise ImportError if ADK not installed
try:
    query_agent = create_query_agent()
except ImportError:
    query_agent = None  # type: ignore

