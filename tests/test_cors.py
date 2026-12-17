import pytest
from fastapi.testclient import TestClient


@pytest.mark.parametrize(
    ("origin", "allowed"),
    [("http://localhost:4321", True), ("https://evil.example", False)],
)
def test_preflight_respects_allowed_origins(client: TestClient, origin: str, allowed: bool) -> None:
    response = client.options(
        "/api/chat", headers={"Origin": origin, "Access-Control-Request-Method": "POST"}
    )

    assert (response.headers.get("access-control-allow-origin") == origin) is allowed
