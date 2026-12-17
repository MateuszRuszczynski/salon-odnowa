import json

from backend.services.rag import build_system_prompt, load_knowledge, read_data


def test_prompt_contains_knowledge_base() -> None:
    assert load_knowledge() in build_system_prompt()


def test_prompt_uses_shared_pricing_and_faq() -> None:
    prompt = build_system_prompt()

    for category in json.loads(read_data("pricing.json")):
        for item in category["items"]:
            assert f"- {item['name']}: {item['price']}" in prompt
    for entry in json.loads(read_data("faq.json")):
        assert entry["a"] in prompt
    assert "{pricing}" not in prompt
    assert "{faq}" not in prompt


def test_knowledge_base_does_not_contradict_price_rule() -> None:
    assert "potwierdzić telefonicznie" not in load_knowledge()
