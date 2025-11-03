"""
Core implementation of tool-exposing classes.
"""


from functools import wraps
from typing import Any, Callable, List
from inspect import signature, ismethod, getmembers
from langchain_core.tools import StructuredTool


# Metadata attribute name for exposed methods
_EXPOSE_ATTR = "_tool_expose_metadata"


def expose(name: str = "", description: str = "") -> Callable:
    """
    Decorator to mark a method for exposure as a LangChain tool.

    Args:
        name: Optional custom name for the tool. If not provided, uses the method name.
        description: Description of what the tool does. Should be detailed enough for
                    an LLM to understand when to use this tool.

    Example:
        @expose(name="calculate_sum", description="Adds two numbers together")
        def add(self, a: int, b: int) -> int:
            return a + b
    """
    def decorator(func: Callable) -> Callable:
        # Store metadata on the function
        setattr(func, _EXPOSE_ATTR, {
            "name": name or func.__name__,
            "description": description or func.__doc__ or f"Executes {func.__name__}",
        })
        return func

    return decorator


class ToolExposingMixin:
    """
    Mixin class that enables automatic exposure of methods as LangChain tools.

    Class Attributes:
        expose_all: If True, all public methods (not starting with _) are exposed as tools.
                   If False (default), only methods decorated with @expose are exposed.

    Methods:
        get_tools(): Returns a list of LangChain StructuredTool objects for all exposed methods.

    Example:
        class Calculator(ToolExposingMixin):
            expose_all = False

            @expose(description="Adds two numbers")
            def add(self, a: int, b: int) -> int:
                return a + b

        calc = Calculator()
        tools = calc.get_tools()  # Returns list of tools for LangChain agents
    """

    expose_all: bool = False

    def get_tools(self) -> List[StructuredTool]:
        """
        Discover and return all exposed methods as LangChain StructuredTool objects.

        Returns:
            List of StructuredTool objects that can be used with LangChain agents.
        """
        tools = []

        # Get all methods of the instance
        for method_name, method in getmembers(self, predicate=lambda m: callable(m)):
            # Skip private/magic methods
            if method_name.startswith("_"):
                continue

            # Skip the get_tools method itself
            if method_name == "get_tools":
                continue

            # Check if method should be exposed
            should_expose = False
            metadata = None

            # Check if method has @expose decorator
            if hasattr(method, _EXPOSE_ATTR):
                should_expose = True
                metadata = getattr(method, _EXPOSE_ATTR)
            # Or if expose_all is True
            elif self.expose_all:
                should_expose = True
                metadata = {
                    "name": method_name,
                    "description": method.__doc__ or f"Executes {method_name}",
                }

            if should_expose and metadata:
                # Create a tool from the bound method
                tool = StructuredTool.from_function(
                    func=method,
                    name=metadata["name"],
                    description=metadata["description"],
                )
                tools.append(tool)

        return tools


class ToolExposingClass(ToolExposingMixin):
    """
    Convenience base class for creating tool-exposing classes.

    This is simply a class that inherits from ToolExposingMixin.
    Use this when you don't need to inherit from another base class.
    Otherwise, use ToolExposingMixin directly with multiple inheritance.

    Example:
        class MyTools(ToolExposingClass):
            @expose(description="Greets a person")
            def greet(self, name: str) -> str:
                return f"Hello, {name}!"
    """
    pass