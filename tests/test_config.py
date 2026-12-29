import pytest
from pydantic import ValidationError

from backend.config import Settings


@pytest.mark.parametrize("field", ["chat_rate_limit", "chat_daily_limit"])
@pytest.mark.parametrize("value", ["", "10-per-minute", "ten/day"])
def test_invalid_limit_stops_startup(field: str, value: str) -> None:
    with pytest.raises(ValidationError):
        Settings.model_validate({field: value})


def test_default_ip_limit_has_a_daily_cap() -> None:
    assert "/day" in Settings.model_fields["chat_rate_limit"].default


def test_origins_ignore_spaces_and_empty_entries() -> None:
    settings = Settings.model_validate({"allowed_origins": "https://a.pl, https://b.pl ,"})

    assert settings.cors_origins == ["https://a.pl", "https://b.pl"]
