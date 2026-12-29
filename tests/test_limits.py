from collections.abc import Callable

import pytest
from conftest import FakeGroqApi
from fastapi.testclient import TestClient

from backend.config import settings
from backend.errors import RATE_LIMIT_MESSAGE

QUESTION = {"messages": [{"role": "user", "content": "Cześć"}]}


@pytest.fixture(autouse=True)
def low_limits(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(settings, "chat_rate_limit", "3/minute")
    monkeypatch.setattr(settings, "chat_daily_limit", "5/day")


def statuses(client: TestClient, count: int) -> list[int]:
    return [client.post("/api/chat", json=QUESTION).status_code for _ in range(count)]


def test_limits_requests_per_ip(client: TestClient, groq_api: FakeGroqApi) -> None:
    assert statuses(client, 4) == [200, 200, 200, 429]
    assert client.post("/api/chat", json=QUESTION).json() == {"detail": RATE_LIMIT_MESSAGE}


def test_daily_limit_is_shared_and_ignores_blocked_requests(
    make_client: Callable[[str], TestClient], groq_api: FakeGroqApi
) -> None:
    assert statuses(make_client("10.0.0.1"), 6) == [200, 200, 200, 429, 429, 429]
    assert statuses(make_client("10.0.0.2"), 3) == [200, 200, 429]
    assert len(groq_api.requests) == 5


def test_one_ip_cannot_use_up_the_shared_pool(
    make_client: Callable[[str], TestClient],
    groq_api: FakeGroqApi,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(settings, "chat_rate_limit", "10/minute;2/day")

    assert statuses(make_client("10.0.0.1"), 6) == [200, 200, 429, 429, 429, 429]
    assert statuses(make_client("10.0.0.2"), 2) == [200, 200]
    assert statuses(make_client("10.0.0.3"), 2) == [200, 429]
