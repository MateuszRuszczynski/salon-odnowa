import shutil
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from backend import content
from backend.main import app
from backend.services.prompt import build_system_prompt, load_knowledge


def test_prompt_contains_knowledge_base() -> None:
    assert load_knowledge() in build_system_prompt()


def test_prompt_uses_shared_pricing_faq_and_phone() -> None:
    prompt = build_system_prompt()

    for category in content.load_pricing():
        for item in category.items:
            assert f"- {item.name}: {item.price}" in prompt
    for entry in content.load_faq():
        assert entry.a.replace("{phone}", content.contact.phone) in prompt
    assert content.contact.phone in prompt
    for placeholder in ("{pricing}", "{faq}", "{phone}", "{knowledge}"):
        assert placeholder not in prompt


def test_knowledge_base_does_not_contradict_price_rule() -> None:
    assert "potwierdzić telefonicznie" not in load_knowledge()


def test_broken_data_stops_startup(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    shutil.copytree(content.DATA_DIR, tmp_path, dirs_exist_ok=True)
    (tmp_path / "pricing.json").write_text('[{"label": "Twarz"}]', encoding="utf-8")
    monkeypatch.setattr(content, "DATA_DIR", tmp_path)

    with pytest.raises(ValidationError), TestClient(app):
        pass
