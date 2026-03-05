import os
from dotenv import load_dotenv

load_dotenv()


def _required_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


OPENROUTER_API_KEY = _required_env("OPENROUTER_API_KEY")
OPENROUTER_BASE_URL = _required_env("OPENROUTER_BASE_URL")
MODEL_NAME = _required_env("MODEL_NAME")
