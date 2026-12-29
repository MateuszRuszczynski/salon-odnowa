import httpx
import pytest
from conftest import FakeGroqApi
from fastapi.testclient import TestClient

from backend.errors import CHAT_UNAVAILABLE_MESSAGE
from backend.services.groq_client import TRUNCATED_REPLY_SUFFIX

QUESTION = {"messages": [{"role": "user", "content": "Cześć"}]}


def test_missing_api_key_returns_503(client: TestClient) -> None:
    response = client.post("/api/chat", json=QUESTION)

    assert response.status_code == 503
    assert response.json() == {"detail": CHAT_UNAVAILABLE_MESSAGE}


@pytest.mark.parametrize("error", [httpx.ReadTimeout, httpx.ConnectError])
def test_network_failure_returns_503(
    client: TestClient, groq_api: FakeGroqApi, error: type[httpx.TransportError]
) -> None:
    groq_api.error = error

    assert client.post("/api/chat", json=QUESTION).status_code == 503


@pytest.mark.parametrize("status", [401, 429, 500])
def test_groq_error_status_returns_503(
    client: TestClient, groq_api: FakeGroqApi, status: int
) -> None:
    groq_api.status = status

    assert client.post("/api/chat", json=QUESTION).status_code == 503


@pytest.mark.parametrize("reply", [None, "", "   "])
def test_empty_model_reply_is_replaced(
    client: TestClient, groq_api: FakeGroqApi, reply: str | None
) -> None:
    groq_api.reply = reply

    response = client.post("/api/chat", json=QUESTION)

    assert response.status_code == 200
    assert response.json()["reply"].startswith("Przepraszam")


def test_response_without_choices_returns_503(client: TestClient, groq_api: FakeGroqApi) -> None:
    groq_api.has_choices = False

    response = client.post("/api/chat", json=QUESTION)

    assert response.status_code == 503
    assert response.json() == {"detail": CHAT_UNAVAILABLE_MESSAGE}


def test_truncated_reply_is_marked(client: TestClient, groq_api: FakeGroqApi) -> None:
    groq_api.reply = "Lifting kosztuje "
    groq_api.finish_reason = "length"

    response = client.post("/api/chat", json=QUESTION)

    assert response.json() == {"reply": f"Lifting kosztuje… {TRUNCATED_REPLY_SUFFIX}"}
