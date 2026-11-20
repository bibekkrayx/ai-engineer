lookup_weather_schema = {
    "type": "function",
    "function": {
        "name": "lookup_weather",
        "description": (
            "Look up live weather data for the given city or place user Open Meteo API. "
            "Use this whenever the temperature, wind speed, or sky condition of a place is asked by the user"
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": (
                        "The city or place to look up weather data. "
                        "For example: London, Kathmandu, Delhi"
                    ),
                }
            },
            "required": ["location"],
        },
    },
}

TOOL_MENU = [lookup_weather_schema]


def tool_catalog() -> list[dict[str, str]]:
    return [
        {
            "name": schema["function"]["name"],
            "description": schema["function"]["description"],
        }
        for schema in TOOL_MENU
    ]
