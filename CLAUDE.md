# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

`tool_exposing_classes` is a lightweight Python framework that allows developers to easily expose class methods as LangChain tools. It provides a decorator-based API and MixIn architecture for converting Python classes into tool-providing objects compatible with LangChain agents, LangGraph ReAct agents, and other AI agent frameworks.

## Project Setup

This project uses **uv** as the Python package manager.

**Installation:**
```bash
uv sync
uv pip install -e .  # Install package in editable mode
```

**Running examples:**
```bash
uv run python examples/basic_usage.py
uv run python examples/langgraph_integration.py
```

**Running tests:**
```bash
uv run pytest
uv run pytest tests/test_core.py -v
```

## Python Version

Requires Python >= 3.13

## Core Architecture

### Key Components

1. **`@expose(name="", description="")` decorator** (`tool_exposing_classes/core.py`)
   - Marks methods for exposure as LangChain tools
   - Stores metadata (name, description) as function attributes using `_EXPOSE_ATTR`
   - Optional parameters default to method name and docstring

2. **`ToolExposingMixin`** (`tool_exposing_classes/core.py`)
   - MixIn class that provides tool-exposing capability
   - Can be added to any class, regardless of existing inheritance
   - Class attribute: `expose_all` (bool, default=False)
     - If True: all public methods (not starting with `_`) are exposed
     - If False: only `@expose` decorated methods are exposed
   - Method: `get_tools()` returns List[StructuredTool]
     - Discovers all exposed methods using `inspect.getmembers()`
     - Skips private methods, magic methods, and `get_tools` itself
     - Converts methods to LangChain `StructuredTool` objects

3. **`ToolExposingClass`** (`tool_exposing_classes/core.py`)
   - Convenience base class that inherits from `ToolExposingMixin`
   - Use when you don't need to inherit from another base class
   - Simpler for users unfamiliar with mixins

### Design Decisions

**Why MixIn Architecture?**
- **Flexibility**: Can add tool-exposing capability to any existing class
- **Multiple inheritance friendly**: Works with existing class hierarchies
- **Composition over inheritance**: More Pythonic and maintainable
- **Non-invasive**: Doesn't force rigid inheritance structure

**Tool Discovery Process:**
1. `get_tools()` iterates through all callable members of the instance
2. Filters out private methods (`_*`) and `get_tools` itself
3. For each method, checks:
   - Does it have `_EXPOSE_ATTR` (decorated with `@expose`)?
   - OR is `expose_all=True` on the class?
4. Extracts metadata (name, description)
5. Creates `StructuredTool.from_function()` with the bound method
6. Returns list of all discovered tools

### File Structure

```
tool_exposing_classes/
├── __init__.py           # Public API exports
├── core.py              # Core implementation (expose, ToolExposingMixin, ToolExposingClass)
examples/
├── basic_usage.py       # Demonstrates all usage patterns
├── langgraph_integration.py  # Shows LangGraph agent integration
tests/
├── test_core.py         # Comprehensive unit tests
```

## Common Development Commands

**Add new dependencies:**
```bash
uv add <package>
```

**Add dev dependencies:**
```bash
uv add --group dev <package>
```

**Run specific test:**
```bash
uv run pytest tests/test_core.py::TestExposeDecorator::test_expose_with_custom_name_and_description -v
```

## Integration Patterns

### Pattern 1: Selective Exposure with Decorator
```python
class Calculator(ToolExposingClass):
    @expose(name="add", description="Add two numbers")
    def add(self, a: int, b: int) -> int:
        return a + b
```

### Pattern 2: Expose All Methods
```python
class MathOps(ToolExposingClass):
    expose_all = True

    def square(self, x: float) -> float:
        return x ** 2
```

### Pattern 3: MixIn with Existing Base Class
```python
class MyService(ExistingBase, ToolExposingMixin):
    @expose(description="Process data")
    def process(self, data: str) -> str:
        return data.upper()
```

### Pattern 4: LangGraph Agent Integration
```python
service = MyService()
tools = service.get_tools()
agent = create_react_agent(model, tools)
```

## Important Notes

- Methods must have type hints for proper tool schema generation
- Description parameter is critical for LLM to understand when to use the tool
- Private methods (starting with `_`) are never exposed, even with `expose_all=True`
- The `get_tools()` method itself is never exposed as a tool
- Tools bind to the instance, so they have access to instance state (`self`)