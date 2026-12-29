from pathlib import Path
from typing import Literal

from limits import parse_many
from pydantic import SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=BASE_DIR / ".env", extra="ignore")

    groq_api_key: SecretStr | None = None
    groq_model: str = "openai/gpt-oss-120b"
    groq_fallback_model: str = "openai/gpt-oss-20b"
    groq_reasoning_effort: Literal["", "low", "medium", "high"] = "low"
    groq_max_tokens: int = 1024
    groq_temperature: float = 0.7
    groq_timeout_seconds: float = 20.0
    groq_max_retries: int = 1
    chat_rate_limit: str = "10/day"
    chat_daily_limit: str = "100/day"
    allowed_origins: str = "http://localhost:4321,http://127.0.0.1:8000"

    @field_validator("chat_rate_limit", "chat_daily_limit")
    @classmethod
    def check_limit(cls, value: str) -> str:
        parse_many(value)
        return value

    @property
    def cors_origins(self) -> list[str]:
        return [origin.strip() for origin in self.allowed_origins.split(",") if origin.strip()]


settings = Settings()
