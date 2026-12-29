import json
import os
from collections.abc import Callable, Iterator
from typing import Any

import httpx
import pytest
from fastapi.testclient import TestClient
from groq import AsyncGroq

os.environ["ALLOWED_ORIGINS"] = "http://localhost:4321"

from backend.config import settings
from backend.limiter import limiter
from backend.main import app
from backend.services import groq_client
from backend.services.prompt import build_system_prompt


class FakeGroqApi:
    def __init__(self) -> None:
        self.requests: list[dict[str, Any]] = []
        self.reply: str | None = "Odpowiedź"
        self.status = 200
        self.finish_reason = "stop"
        self.has_choices = True
        self.failing_models: dict[str, int] = {}
        self.error: type[httpx.TransportError] | None = None

    def handle(self, request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content)
        self.requests.append(body)
        if self.error:
            raise self.error("simulated failure", request=request)
        status = self.failing_models.get(body["model"], self.status)
        if status != 200:
            return httpx.Response(status, json={}, headers={"retry-after": "30"})
        message = {"role": "assistant", "content": self.reply}
        choice = {"index": 0, "finish_reason": self.finish_reason, "message": message}
        return httpx.Response(
            200,
            json={
                "id": "test",
                "object": "chat.completion",
                "created": 0,
                "model": settings.groq_model,
                "choices": [choice] if self.has_choices else [],
            },
        )


@pytest.fixture(autouse=True)
def isolated_app(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    monkeypatch.setattr(settings, "groq_api_key", None)
    monkeypatch.setattr(settings, "groq_model", "primary-model")
    monkeypatch.setattr(settings, "groq_fallback_model", "fallback-model")
    monkeypatch.setattr(settings, "chat_rate_limit", "10/minute")
    monkeypatch.setattr(settings, "chat_daily_limit", "500/day")
    monkeypatch.setattr(groq_client, "_client", None)
    limiter.reset()
    build_system_prompt.cache_clear()
    yield
    limiter.reset()
    build_system_prompt.cache_clear()


@pytest.fixture
def groq_api(monkeypatch: pytest.MonkeyPatch) -> FakeGroqApi:
    fake = FakeGroqApi()
    http_client = httpx.AsyncClient(transport=httpx.MockTransport(fake.handle))
    client = AsyncGroq(api_key="test-key", max_retries=0, http_client=http_client)
    monkeypatch.setattr(groq_client, "_client", client)
    return fake


@pytest.fixture
def make_client() -> Callable[[str], TestClient]:
    def make(ip: str) -> TestClient:
        return TestClient(app, client=(ip, 50000))

    return make


@pytest.fixture
def client(make_client: Callable[[str], TestClient]) -> TestClient:
    return make_client("10.0.0.1")
