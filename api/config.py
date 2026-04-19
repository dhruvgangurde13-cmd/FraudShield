"""Application configuration loaded from environment variables and .env file."""

import os
from dotenv import load_dotenv

load_dotenv()  # .env file values; OS env vars take priority


class AppConfig:
    """Typed configuration with env var → .env → default priority chain."""

    gemini_api_key: str | None = os.getenv("GEMINI_API_KEY")
    gemini_primary_model: str = os.getenv("GEMINI_PRIMARY_MODEL", "gemini-3.1-pro-preview")
    gemini_fallback_model: str = os.getenv("GEMINI_FALLBACK_MODEL", "gemini-2.5-flash")
    gemini_timeout_seconds: int = int(os.getenv("GEMINI_TIMEOUT_SECONDS", "12"))
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///fraudshield.db")
    api_host: str = os.getenv("API_HOST", "0.0.0.0")
    api_port: int = int(os.getenv("API_PORT", "8000"))


config = AppConfig()
