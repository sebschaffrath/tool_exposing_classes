"""
Quick demo of the tool_exposing_classes framework.
For more comprehensive examples, see the examples/ directory.
"""

from tool_exposing_classes import ToolExposingClass, expose


class QuickDemo(ToolExposingClass):
    """A simple class to demonstrate the framework."""

    @expose(name="greet", description="Greet someone by name")
    def greet(self, name: str) -> str:
        """Greet a person."""
        return f"Hello, {name}!"

    @expose(name="add", description="Add two numbers together")
    def add(self, a: int, b: int) -> int:
        """Add two numbers."""
        return a + b


def main():
    print("=" * 60)
    print("tool_exposing_classes - Quick Demo")
    print("=" * 60)

    demo = QuickDemo()
    tools = demo.get_tools()

    print(f"\nDiscovered {len(tools)} tools:")
    for tool in tools:
        print(f"  - {tool.name}: {tool.description}")

    # Find tools by name for reliable invocation
    tool_dict = {tool.name: tool for tool in tools}

    print("\nTesting tools:")
    print(f"  greet('World'): {tool_dict['greet'].invoke({'name': 'World'})}")
    print(f"  add(5, 3): {tool_dict['add'].invoke({'a': 5, 'b': 3})}")

    print("\n" + "=" * 60)
    print("See examples/ directory for more comprehensive examples!")
    print("=" * 60)


if __name__ == "__main__":
    main()
