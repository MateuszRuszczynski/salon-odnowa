from backend.services.rag import build_system_prompt, load_knowledge


def test_prompt_contains_knowledge_base() -> None:
    assert load_knowledge() in build_system_prompt()


def test_knowledge_base_does_not_contradict_price_rule() -> None:
    assert "potwierdzić telefonicznie" not in load_knowledge()
