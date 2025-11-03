"""
Tests for tool_exposing_classes core functionality.
"""

import pytest
from tool_exposing_classes import ToolExposingClass, ToolExposingMixin, expose


class TestExposeDecorator:
    """Test the @expose decorator."""

    def test_expose_with_custom_name_and_description(self):
        """Test that @expose stores metadata correctly."""

        class TestClass(ToolExposingClass):
            @expose(name="custom_name", description="Custom description")
            def method(self):
                pass

        # Check metadata is stored
        assert hasattr(TestClass.method, "_tool_expose_metadata")
        metadata = getattr(TestClass.method, "_tool_expose_metadata")
        assert metadata["name"] == "custom_name"
        assert metadata["description"] == "Custom description"

    def test_expose_with_defaults(self):
        """Test that @expose uses method name and docstring as defaults."""

        class TestClass(ToolExposingClass):
            @expose()
            def my_method(self):
                """My docstring"""
                pass

        metadata = getattr(TestClass.my_method, "_tool_expose_metadata")
        assert metadata["name"] == "my_method"
        assert metadata["description"] == "My docstring"


class TestToolExposingMixin:
    """Test the ToolExposingMixin class."""

    def test_expose_all_false_by_default(self):
        """Test that expose_all defaults to False."""
        assert ToolExposingMixin.expose_all is False

    def test_get_tools_with_expose_decorator(self):
        """Test that get_tools returns tools for @expose decorated methods."""

        class Calculator(ToolExposingClass):
            @expose(name="add", description="Add two numbers")
            def add(self, a: int, b: int) -> int:
                return a + b

            def not_exposed(self):
                """This should not be exposed."""
                pass

        calc = Calculator()
        tools = calc.get_tools()

        assert len(tools) == 1
        assert tools[0].name == "add"
        assert tools[0].description == "Add two numbers"

    def test_get_tools_with_expose_all(self):
        """Test that get_tools returns all public methods when expose_all=True."""

        class MathOps(ToolExposingClass):
            expose_all = True

            def square(self, x: float) -> float:
                """Square a number."""
                return x ** 2

            def cube(self, x: float) -> float:
                """Cube a number."""
                return x ** 3

            def _private(self):
                """Should not be exposed."""
                pass

        ops = MathOps()
        tools = ops.get_tools()

        # Should have 2 tools (square and cube, but not _private or get_tools)
        assert len(tools) == 2
        tool_names = {tool.name for tool in tools}
        assert "square" in tool_names
        assert "cube" in tool_names
        assert "_private" not in tool_names
        assert "get_tools" not in tool_names

    def test_tool_invocation(self):
        """Test that generated tools can be invoked correctly."""

        class Calculator(ToolExposingClass):
            @expose(description="Add two numbers")
            def add(self, a: int, b: int) -> int:
                return a + b

        calc = Calculator()
        tools = calc.get_tools()
        add_tool = tools[0]

        # Test invocation
        result = add_tool.invoke({"a": 5, "b": 3})
        assert result == 8

    def test_mixin_with_existing_base_class(self):
        """Test that ToolExposingMixin works with multiple inheritance."""

        class ExistingBase:
            def __init__(self, value: str):
                self.value = value

        class MyClass(ExistingBase, ToolExposingMixin):
            @expose(description="Get the value")
            def get_value(self) -> str:
                return self.value

        obj = MyClass(value="test")
        tools = obj.get_tools()

        assert len(tools) == 1
        assert tools[0].name == "get_value"
        result = tools[0].invoke({})
        assert result == "test"

    def test_expose_all_ignores_magic_methods(self):
        """Test that expose_all doesn't expose magic methods."""

        class MyClass(ToolExposingClass):
            expose_all = True

            def __init__(self):
                pass

            def __str__(self):
                return "MyClass"

            def public_method(self):
                """Public method."""
                return "public"

        obj = MyClass()
        tools = obj.get_tools()

        # Should only have public_method
        assert len(tools) == 1
        assert tools[0].name == "public_method"

    def test_multiple_exposed_methods(self):
        """Test class with multiple exposed methods."""

        class MultiTool(ToolExposingClass):
            @expose(name="tool1", description="First tool")
            def method1(self) -> str:
                return "result1"

            @expose(name="tool2", description="Second tool")
            def method2(self) -> str:
                return "result2"

            @expose(name="tool3", description="Third tool")
            def method3(self, x: int) -> int:
                return x * 2

        obj = MultiTool()
        tools = obj.get_tools()

        assert len(tools) == 3
        tool_names = {tool.name for tool in tools}
        assert tool_names == {"tool1", "tool2", "tool3"}

        # Test invocation of each
        tool_dict = {tool.name: tool for tool in tools}
        assert tool_dict["tool1"].invoke({}) == "result1"
        assert tool_dict["tool2"].invoke({}) == "result2"
        assert tool_dict["tool3"].invoke({"x": 5}) == 10


class TestToolExposingClass:
    """Test the ToolExposingClass convenience base class."""

    def test_is_subclass_of_mixin(self):
        """Test that ToolExposingClass inherits from ToolExposingMixin."""
        assert issubclass(ToolExposingClass, ToolExposingMixin)

    def test_can_use_as_base_class(self):
        """Test that ToolExposingClass can be used as a base class."""

        class MyTools(ToolExposingClass):
            @expose(description="Do something")
            def do_something(self) -> str:
                return "done"

        obj = MyTools()
        tools = obj.get_tools()
        assert len(tools) == 1
        assert tools[0].invoke({}) == "done"