import httpx
import pytest
from conftest import FakeGroqApi
from fastapi.testclient import TestClient
from groq import AsyncGroq

from backend.config import settings
from backend.services import groq_client

QUESTION = {"messages": [{"role": "user", "content": "Cześć"}]}


@pytest.fixture
def retrying_api(groq_api: FakeGroqApi, monkeypatch: pytest.MonkeyPatch) -> FakeGroqApi:
    http_client = httpx.AsyncClient(transport=httpx.MockTransport(groq_api.handle))
    client = AsyncGroq(api_key="test-key", max_retries=1, http_client=http_client)
    monkeypatch.setattr(groq_client, "_client", client)
    return groq_api


def models(api: FakeGroqApi) -> list[str]:
    return [request["model"] for request in api.requests]


@pytest.mark.parametrize("status", [404, 429, 500])
def test_fallback_answers_at_once_when_primary_fails(
    client: TestClient, retrying_api: FakeGroqApi, status: int
) -> None:
    retrying_api.failing_models = {"primary-model": status}

    response = client.post("/api/chat", json=QUESTION)

    assert response.status_code == 200
    assert models(retrying_api) == ["primary-model", "fallback-model"]


def test_primary_model_is_used_when_it_works(client: TestClient, groq_api: FakeGroqApi) -> None:
    client.post("/api/chat", json=QUESTION)

    assert models(groq_api) == ["primary-model"]


def test_returns_503_when_both_models_fail(client: TestClient, groq_api: FakeGroqApi) -> None:
    groq_api.status = 429

    assert client.post("/api/chat", json=QUESTION).status_code == 503
    assert models(groq_api) == ["primary-model", "fallback-model"]


def test_bad_api_key_does_not_try_the_fallback(client: TestClient, groq_api: FakeGroqApi) -> None:
    groq_api.status = 401

    assert client.post("/api/chat", json=QUESTION).status_code == 503
    assert models(groq_api) == ["primary-model"]


def test_fallback_can_be_turned_off(
    client: TestClient, groq_api: FakeGroqApi, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(settings, "groq_fallback_model", "")
    groq_api.status = 429

    assert client.post("/api/chat", json=QUESTION).status_code == 503
    assert models(groq_api) == ["primary-model"]
