from weather_agent.tools.lookup_weather import weather_lookup

TOOL_FUNCTIONS = {
    "lookup_weather": weather_lookup,
}

__all__ = ["TOOL_FUNCTIONS", "lookup_weather"]