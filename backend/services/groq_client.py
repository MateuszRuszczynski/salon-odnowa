import os

from groq import AsyncGroq

MODEL = "llama-3.3-70b-versatile"
MAX_TOKENS = 1024
TEMPERATURE = 0.7

_client: AsyncGroq | None = None


def get_client() -> AsyncGroq:
    """Zwraca singleton klienta Groq. Klucz API pobierany z .env."""
    global _client
    if _client is None:
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise RuntimeError("Brak zmiennej środowiskowej GROQ_API_KEY.")
        _client = AsyncGroq(api_key=api_key)
    return _client


async def chat_completion(system_prompt: str, user_message: str) -> str:
    """Wysyła wiadomość do Groq i zwraca odpowiedź modelu."""
    client = get_client()

    response = await client.chat.completions.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        temperature=TEMPERATURE,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ],
    )

    content = response.choices[0].message.content
    if content is None:
        return "Przepraszam, nie udało mi się wygenerować odpowiedzi."
    return str(content)
