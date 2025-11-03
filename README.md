# tool_exposing_classes

A lightweight Python framework for exposing class methods as LangChain tools. This framework makes it easy to convert Python classes into tool-providing objects that can be used with LangChain agents, LangGraph ReAct agents, and other AI agent frameworks.

## Features

- **Simple decorator syntax**: Use `@expose()` to mark methods as tools
- **Flexible exposure modes**: Expose all methods with `expose_all=True` or selectively with decorators
- **MixIn architecture**: Add tool-exposing capability to any existing class
- **Type-safe**: Leverages Python type hints for tool schema generation
- **LangChain native**: Generates `StructuredTool` objects compatible with all LangChain agents

## Installation

### For Development

```bash
# Clone the repository
git clone https://github.com/yourusername/tool-exposing-classes.git
cd tool-exposing-classes

# Install dependencies
uv sync

# Install in editable mode
uv pip install -e .
```

### From PyPI (Coming Soon)

```bash
# Using uv (recommended)
uv add tool-exposing-classes

# Or using pip
pip install tool-exposing-classes
```

## Quick Start

### Basic Usage with Decorator

```python
from tool_exposing_classes import ToolExposingClass, expose

class Calculator(ToolExposingClass):
    @expose(
        name="add_numbers",
        description="Adds two numbers together"
    )
    def add(self, a: int, b: int) -> int:
        return a + b

# Create instance and get tools
calc = Calculator()
tools = calc.get_tools()  # Returns list of LangChain StructuredTool objects
```

### Expose All Methods

```python
class MathOperations(ToolExposingClass):
    expose_all = True  # Expose all public methods

    def square(self, x: float) -> float:
        """Calculate the square of a number."""
        return x ** 2

    def cube(self, x: float) -> float:
        """Calculate the cube of a number."""
        return x ** 3
```

### Using with Existing Base Classes

```python
from tool_exposing_classes import ToolExposingMixin, expose

class MyExistingBase:
    pass

class MyService(MyExistingBase, ToolExposingMixin):
    @expose(description="Process data")
    def process(self, data: str) -> str:
        return data.upper()
```

## Integration with LangChain/LangGraph

```python
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI
from tool_exposing_classes import ToolExposingClass, expose

class WeatherService(ToolExposingClass):
    @expose(description="Get current weather for a location")
    def get_weather(self, location: str) -> str:
        return f"Weather in {location}: Sunny, 22°C"

# Create agent with tools
weather = WeatherService()
model = ChatOpenAI(model="gpt-4")
agent = create_react_agent(model, weather.get_tools())

# Use the agent
result = agent.invoke({
    "messages": [("user", "What's the weather in Paris?")]
})
```

## API Reference

### `@expose(name="", description="")`

Decorator to mark a method for exposure as a LangChain tool.

- `name` (str, optional): Custom name for the tool. Defaults to method name.
- `description` (str, optional): Description of the tool for LLM context. Defaults to method docstring.

### `ToolExposingMixin`

MixIn class that provides tool-exposing capability.

**Class Attributes:**
- `expose_all` (bool): If True, expose all public methods. Default: False.

**Methods:**
- `get_tools() -> List[StructuredTool]`: Returns list of LangChain tools.

### `ToolExposingClass`

Convenience base class that inherits from `ToolExposingMixin`. Use when you don't need another base class.

## Examples

See the `examples/` directory for more detailed examples:
- `basic_usage.py`: Comprehensive examples of all usage patterns
- `langgraph_integration.py`: Integration with LangGraph ReAct agents

## Design Philosophy

This framework uses a **MixIn architecture** for maximum flexibility:

- Add tool-exposing capability to any class, regardless of inheritance hierarchy
- Compose with other mixins and frameworks
- Keep your domain logic separate from tool registration
- Non-invasive and Pythonic

## Development

```bash
# Setup
uv sync
uv pip install -e .

# Run tests
uv run pytest
uv run pytest -v  # Verbose output

# Run examples
uv run python main.py
uv run python examples/basic_usage.py
uv run python examples/langgraph_integration.py
```

## License

MIT
