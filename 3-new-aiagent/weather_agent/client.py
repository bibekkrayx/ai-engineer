import os
from dataclasses import dataclass

from openai import OpenAI


@dataclass
class Provider:
    name: str
    env_var: str
    is_free: bool
    base_url: str | None
    model: str

PROVIDER = [
    Provider(
        name="OpenAI",
        env_var="OPENAI_API_KEY",
        is_free=False,
        base_url = None,
        model = "gpt-5-nano-2025-08-07",
    )
]

def select_provider() -> Provider:
    for provider in PROVIDER:
        if os.getenv(provider.env_var):
            return provider

    raise RuntimeError("No provider found")

def select_model_and_client() -> tuple[OpenAI, str, Provider]:
    provider = select_provider()
    api_key = os.getenv(provider.env_var)

    if provider.base_url is None:
        client = OpenAI(
            api_key=api_key,
        )
    else:
        client = OpenAI(api_key=api_key, base_url=provider.base_url)

    return client, provider.model, provider



