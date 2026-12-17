from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=BASE_DIR / ".env", extra="ignore")

    groq_api_key: SecretStr | None = None
    groq_model: str = "qwen/qwen3.8-27b"
    groq_max_tokens: int = 1024
    groq_temperature: float = 0.7
    groq_timeout_seconds: float = 20.0
    groq_max_retries: int = 1
    chat_rate_limit: str = "10/minute"
    chat_daily_limit: str = "500/day"
    allowed_origins: str = "http://localhost:4321,http://127.0.0.1:8000"


settings = Settings()
