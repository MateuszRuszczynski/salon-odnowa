import logging
import os

from groq import AsyncGroq, GroqError

from backend.errors import LLMUnavailableError

MODEL = "qwen/qwen3.8-27b"
MAX_TOKENS = 1024
TEMPERATURE = 0.7
TIMEOUT_SECONDS = 20.0
MAX_RETRIES = 1

logger = logging.getLogger(__name__)

_client: AsyncGroq | None = None


def get_client() -> AsyncGroq:
    global _client
    if _client is None:
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            logger.error("GROQ_API_KEY environment variable is not set.")
            raise LLMUnavailableError
        _client = AsyncGroq(api_key=api_key, timeout=TIMEOUT_SECONDS, max_retries=MAX_RETRIES)
    return _client


async def chat_completion(system_prompt: str, user_message: str) -> str:
    client = get_client()

    try:
        response = await client.chat.completions.create(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            temperature=TEMPERATURE,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
        )
    except GroqError as exc:
        logger.exception("Groq API call failed.")
        raise LLMUnavailableError from exc

    content = response.choices[0].message.content
    if not content:
        logger.warning("Groq returned an empty response.")
        return "Przepraszam, nie udało mi się wygenerować odpowiedzi."
    return str(content)
