from pathlib import Path

KNOWLEDGE_PATH = Path(__file__).parent.parent / "data" / "knowledge.md"

SYSTEM_PROMPT_TEMPLATE = """Jesteś asystentką salonu urody Odnowa w Pieniężnie, prowadzonego przez Paulę Bryndzię.
Odpowiadasz na pytania klientek w sposób ciepły, pomocny i profesjonalny.
Piszesz po polsku. Jeśli pytanie dotyczy rezerwacji, zawsze podajesz numer telefonu: 789 324 044.

Odpowiadaj wyłącznie na podstawie poniższej bazy wiedzy. Jeśli nie znasz odpowiedzi,
powiedz to wprost i zaproponuj kontakt telefoniczny lub przez media społecznościowe.
Nie wymyślaj cen ani usług, których nie ma w bazie wiedzy.

---

{knowledge}
"""


def load_knowledge() -> str:
    """Wczytuje bazę wiedzy z pliku Markdown."""
    if not KNOWLEDGE_PATH.exists():
        raise FileNotFoundError(f"Brak pliku bazy wiedzy: {KNOWLEDGE_PATH}")
    return KNOWLEDGE_PATH.read_text(encoding="utf-8")


def build_system_prompt() -> str:
    """Buduje system prompt z aktualną bazą wiedzy."""
    knowledge = load_knowledge()
    return SYSTEM_PROMPT_TEMPLATE.format(knowledge=knowledge)
