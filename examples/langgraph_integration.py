"""
Example of integrating tool_exposing_classes with LangGraph ReAct agent.

This demonstrates how to use the framework with a real LangChain/LangGraph agent.
"""

from tool_exposing_classes import ToolExposingClass, expose


class WeatherService(ToolExposingClass):
    """
    Example service that provides weather-related tools.
    In a real application, this would connect to a weather API.
    """

    expose_all = False

    def __init__(self, api_key: str = "demo"):
        self.api_key = api_key

    @expose(
        name="get_current_weather",
        description="Get the current weather for a specific location. Returns temperature in Celsius and weather conditions."
    )
    def get_weather(self, location: str) -> str:
        """Get current weather for a location."""
        # Mock implementation
        return f"The weather in {location} is sunny with a temperature of 22°C"

    @expose(
        name="get_forecast",
        description="Get the weather forecast for the next N days for a specific location"
    )
    def get_forecast(self, location: str, days: int = 3) -> str:
        """Get weather forecast."""
        # Mock implementation
        return f"Forecast for {location} over next {days} days: Mostly sunny, temperatures between 18-25°C"


class DatabaseService(ToolExposingClass):
    """
    Example service that provides database query tools.
    """

    expose_all = False

    @expose(
        name="query_users",
        description="Query users from the database by name or email. Returns user information."
    )
    def query_users(self, search_term: str) -> str:
        """Query users from database."""
        # Mock implementation
        return f"Found 2 users matching '{search_term}': user1@example.com, user2@example.com"

    @expose(
        name="count_records",
        description="Count the total number of records in a specified database table"
    )
    def count_records(self, table_name: str) -> int:
        """Count records in a table."""
        # Mock implementation
        return 42


def create_agent_with_tools():
    """
    Example of how to create a LangGraph ReAct agent with tools from multiple services.

    This function shows how to:
    1. Instantiate multiple tool-exposing classes
    2. Collect all their tools
    3. Pass them to a LangGraph agent
    """

    # Instantiate services
    weather_service = WeatherService(api_key="your-api-key")
    db_service = DatabaseService()

    # Collect all tools from all services
    all_tools = []
    all_tools.extend(weather_service.get_tools())
    all_tools.extend(db_service.get_tools())

    print(f"Total tools available: {len(all_tools)}")
    print("\nAvailable tools:")
    for tool in all_tools:
        print(f"  - {tool.name}: {tool.description}")

    # Now you would create your LangGraph agent with these tools:
    #
    # from langgraph.prebuilt import create_react_agent
    # from langchain_openai import ChatOpenAI
    #
    # model = ChatOpenAI(model="gpt-4")
    # agent = create_react_agent(model, all_tools)
    #
    # # Use the agent
    # result = agent.invoke({
    #     "messages": [("user", "What's the weather in Paris?")]
    # })

    return all_tools


def main():
    """Demonstrate LangGraph integration."""
    print("=" * 60)
    print("LangGraph Integration Example")
    print("=" * 60)

    tools = create_agent_with_tools()

    print("\n" + "=" * 60)
    print("Testing tools individually:")
    print("=" * 60)

    # Create a dictionary for easy tool lookup by name
    tool_dict = {tool.name: tool for tool in tools}

    # Test weather tool
    result = tool_dict["get_current_weather"].invoke({"location": "Paris"})
    print(f"\nget_current_weather:")
    print(f"  Result: {result}")

    # Test forecast tool
    result = tool_dict["get_forecast"].invoke({"location": "London", "days": 5})
    print(f"\nget_forecast:")
    print(f"  Result: {result}")

    # Test database tools
    result = tool_dict["query_users"].invoke({"search_term": "john"})
    print(f"\nquery_users:")
    print(f"  Result: {result}")

    result = tool_dict["count_records"].invoke({"table_name": "users"})
    print(f"\ncount_records:")
    print(f"  Result: {result}")

    print("\n" + "=" * 60)
    print("Tools are ready for LangGraph ReAct agent!")
    print("=" * 60)


if __name__ == "__main__":
    main()