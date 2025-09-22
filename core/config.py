# core/config.py
import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Trading Dashboard API"
    VERSION: str = "1.0.0"
    DEBUG: bool = True

    # CORS
    ALLOWED_ORIGINS: list[str] = ["*"]  # update with your frontend URL in production

    # WebSocket
    MAX_CONNECTIONS: int = 100

    # Example external API keys (if needed in the future)
    # ALPHA_VANTAGE_API_KEY: str | None = None

    class Config:
        env_file = ".env"

settings = Settings()
