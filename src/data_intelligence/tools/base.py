"""
Base Tools
==========

Base utilities and decorators for ADK tools.
"""

import functools
import logging
from typing import Any, Callable, TypeVar

from data_intelligence.core.exceptions import ToolError

logger = logging.getLogger(__name__)

F = TypeVar("F", bound=Callable[..., Any])


def tool_wrapper(tool_name: str) -> Callable[[F], F]:
    """Decorator that wraps tool functions with error handling and logging.
    
    Args:
        tool_name: Name of the tool for error reporting.
        
    Returns:
        Decorated function with error handling.
    """

    def decorator(func: F) -> F:
        @functools.wraps(func)
        async def async_wrapper(*args: Any, **kwargs: Any) -> Any:
            logger.info(f"Tool '{tool_name}' called with kwargs: {kwargs}")
            try:
                result = await func(*args, **kwargs)
                logger.info(f"Tool '{tool_name}' completed successfully")
                return result
            except ToolError:
                raise
            except Exception as e:
                logger.exception(f"Tool '{tool_name}' failed: {e}")
                raise ToolError(
                    message=str(e),
                    tool_name=tool_name,
                    details={"args": args, "kwargs": kwargs},
                ) from e

        @functools.wraps(func)
        def sync_wrapper(*args: Any, **kwargs: Any) -> Any:
            logger.info(f"Tool '{tool_name}' called with kwargs: {kwargs}")
            try:
                result = func(*args, **kwargs)
                logger.info(f"Tool '{tool_name}' completed successfully")
                return result
            except ToolError:
                raise
            except Exception as e:
                logger.exception(f"Tool '{tool_name}' failed: {e}")
                raise ToolError(
                    message=str(e),
                    tool_name=tool_name,
                    details={"args": args, "kwargs": kwargs},
                ) from e

        # Return appropriate wrapper based on function type
        import asyncio
        if asyncio.iscoroutinefunction(func):
            return async_wrapper  # type: ignore
        return sync_wrapper  # type: ignore

    return decorator


def format_tool_result(data: Any, message: str | None = None) -> dict[str, Any]:
    """Format a tool result for consistent agent consumption.
    
    Args:
        data: The result data.
        message: Optional message describing the result.
        
    Returns:
        Formatted result dictionary.
    """
    result: dict[str, Any] = {"success": True, "data": data}
    if message:
        result["message"] = message
    return result


def format_tool_error(error: Exception, tool_name: str) -> dict[str, Any]:
    """Format a tool error for consistent agent consumption.
    
    Args:
        error: The exception that occurred.
        tool_name: Name of the tool that failed.
        
    Returns:
        Formatted error dictionary.
    """
    return {
        "success": False,
        "error": str(error),
        "tool": tool_name,
    }
