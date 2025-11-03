"""
Example usage of the tool_exposing_classes framework.

This demonstrates:
1. Using the @expose decorator with custom tool metadata
2. Using expose_all=True to expose all methods
3. Using ToolExposingMixin with an existing base class
4. Using the convenience ToolExposingClass base class
"""

from tool_exposing_classes import ToolExposingMixin, ToolExposingClass, expose


# Example 1: Using @expose decorator with ToolExposingClass
class Calculator(ToolExposingClass):
    """A calculator that exposes specific methods as tools."""

    expose_all = False

    @expose(
        name="add_numbers",
        description="Adds two numbers together and returns the sum"
    )
    def add(self, a: int, b: int) -> int:
        """Add two numbers."""
        return a + b

    @expose(
        name="multiply_numbers",
        description="Multiplies two numbers together and returns the product"
    )
    def multiply(self, a: int, b: int) -> int:
        """Multiply two numbers."""
        return a * b

    def _internal_method(self):
        """This won't be exposed (private method)."""
        pass

    def not_exposed(self):
        """This won't be exposed (no @expose decorator)."""
        pass


# Example 2: Using expose_all=True
class MathOperations(ToolExposingClass):
    """A class that exposes ALL public methods as tools."""

    expose_all = True

    def square(self, x: float) -> float:
        """Calculate the square of a number."""
        return x ** 2

    def cube(self, x: float) -> float:
        """Calculate the cube of a number."""
        return x ** 3

    def sqrt(self, x: float) -> float:
        """Calculate the square root of a number."""
        return x ** 0.5


# Example 3: Using ToolExposingMixin with existing base class
class DataProcessor:
    """Existing base class with its own functionality."""

    def __init__(self, data_source: str):
        self.data_source = data_source


class TextAnalyzer(DataProcessor, ToolExposingMixin):
    """
    Combines existing functionality with tool-exposing capability.
    Demonstrates how ToolExposingMixin works with multiple inheritance.
    """

    expose_all = False

    def __init__(self, data_source: str):
        super().__init__(data_source)

    @expose(
        name="count_words",
        description="Counts the number of words in the given text"
    )
    def count_words(self, text: str) -> int:
        """Count words in text."""
        return len(text.split())

    @expose(
        name="to_uppercase",
        description="Converts text to uppercase"
    )
    def uppercase(self, text: str) -> str:
        """Convert text to uppercase."""
        return text.upper()


def main():
    """Demonstrate the framework usage."""

    print("=" * 60)
    print("Example 1: Calculator with @expose decorator")
    print("=" * 60)
    calc = Calculator()
    calc_tools = calc.get_tools()
    print(f"Number of tools: {len(calc_tools)}")
    for tool in calc_tools:
        print(f"  - {tool.name}: {tool.description}")

    # Test the tools (find by name for reliability)
    calc_tool_dict = {tool.name: tool for tool in calc_tools}
    print(f"\nTesting add_numbers(5, 3): {calc_tool_dict['add_numbers'].invoke({'a': 5, 'b': 3})}")
    print(f"Testing multiply_numbers(4, 7): {calc_tool_dict['multiply_numbers'].invoke({'a': 4, 'b': 7})}")

    print("\n" + "=" * 60)
    print("Example 2: MathOperations with expose_all=True")
    print("=" * 60)
    math_ops = MathOperations()
    math_tools = math_ops.get_tools()
    print(f"Number of tools: {len(math_tools)}")
    for tool in math_tools:
        print(f"  - {tool.name}: {tool.description}")

    # Test the tools (find by name for reliability)
    math_tool_dict = {tool.name: tool for tool in math_tools}
    print(f"\nTesting square(5): {math_tool_dict['square'].invoke({'x': 5})}")
    print(f"Testing cube(3): {math_tool_dict['cube'].invoke({'x': 3})}")

    print("\n" + "=" * 60)
    print("Example 3: TextAnalyzer with MixIn and existing base class")
    print("=" * 60)
    analyzer = TextAnalyzer(data_source="input.txt")
    analyzer_tools = analyzer.get_tools()
    print(f"Number of tools: {len(analyzer_tools)}")
    for tool in analyzer_tools:
        print(f"  - {tool.name}: {tool.description}")

    # Test the tools (find by name for reliability)
    analyzer_tool_dict = {tool.name: tool for tool in analyzer_tools}
    test_text = "Hello world from tool exposing classes"
    print(f"\nTesting count_words('{test_text}'): {analyzer_tool_dict['count_words'].invoke({'text': test_text})}")
    print(f"Testing to_uppercase('hello'): {analyzer_tool_dict['to_uppercase'].invoke({'text': 'hello'})}")

    print("\n" + "=" * 60)
    print("Ready for LangChain integration!")
    print("=" * 60)
    print("These tools can now be used with LangChain agents, such as:")
    print("  - create_react_agent()")
    print("  - LangGraph ReAct agent")
    print("  - Any other agent that accepts tools")


if __name__ == "__main__":
    main()