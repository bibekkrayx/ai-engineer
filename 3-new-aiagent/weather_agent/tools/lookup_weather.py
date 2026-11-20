import requests
from weather_agent.config import GEOCODE_URL, WEATHER_REQUEST_TIMEOUT, FORECAST_URL

WEATHER_CODE: dict[int, str] = {
	0: "Clear sky",
	1: "Mainly clear",
	2: "Partly cloudy",
	3: "Overcast",
	45: "Fog",
	48: "Depositing rime fog",
	51: "Light drizzle",
	53: "Moderate drizzle",
	55: "Dense drizzle",
	56: "Light freezing drizzle",
	57: "Dense freezing drizzle",
	61: "Slight rain",
	63: "Moderate rain",
	65: "Heavy rain",
	66: "Light freezing rain",
	67: "Heavy freezing rain",
	71: "Slight snowfall",
	73: "Moderate snowfall",
	75: "Heavy snowfall",
	77: "Snow grains",
	80: "Slight rain showers",
	81: "Moderate rain showers",
	82: "Violent rain showers",
	85: "Slight snow showers",
	86: "Heavy snow showers",
	95: "Thunderstorm",
	96: "Thunderstorm with slight hail",
	97: "Heavy thunderstorm",
	99: "Thunderstorm with heavy hail"
}

def weather_lookup(location: str) -> str:
    try:
        geo = requests.get(
            GEOCODE_URL,
            params={"name": location, "count": 1},
            timeout=WEATHER_REQUEST_TIMEOUT,
        )

        geo.raise_for_status()

        matches = geo.json().get("results")

        if not matches:
            return f"No locations found for {location}"

        place = matches[0]

        lat, lon = place.get("latitude"), place.get("longitude")

        label = ", ".join(
            part for part in (place.get("name"), place.get("country")) if part
        )

        forcast = requests.get(
            FORECAST_URL,
            params={"longitude": lon, "latitude": lat, "current": ["temperature_2m", "weather_code", "wind_speed_10m"]},
            timeout=WEATHER_REQUEST_TIMEOUT,
        )

        forcast.raise_for_status()

        current = forcast.json().get("current")
        temperature = current.get("temperature_2m")
        wind_speed = current.get("wind_speed_10m")

        sky = WEATHER_CODE.get(current.get("weather_code"), "Unknown")
        wind_note = f", wind {wind_speed} km/h" if wind_speed else ""

        return f"The temperature of {label} is {temperature}°C, the sky is {sky}{wind_note}"
    except requests.exceptions.RequestException as e:
        return f"An error occurred while requesting weather data: {e}"
    except Exception as e:
        return f"An error occurred while looking up {location}: {e}"