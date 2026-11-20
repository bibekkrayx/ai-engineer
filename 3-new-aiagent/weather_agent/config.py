import os
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()  # Load environment variables from .env file


GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_REQUEST_TIMEOUT = int(os.getenv("WEATHER_REQUEST_TIMEOUT", 10))

ROOT_PROJECT = Path(__file__).resolve().parent.parent

PROMPT_DIR = ROOT_PROJECT / "weather_agent" / "prompts"

MAX_TURNS = int(os.getenv("MAX_TURN", 10))

MAX_TOKENS = int(os.getenv("MAX_TOKENS", "4096"))