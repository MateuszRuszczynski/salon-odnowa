import logging

from groq import AsyncGroq, GroqError
from groq.types.chat import ChatCompletionMessageParam

from backend.config import settings
from backend.errors import LLMUnavailableError
from backend.schemas import ChatMessage

logger = logging.getLogger(__name__)

_client: AsyncGroq | None = None


def get_client() -> AsyncGroq:
    global _client
    if _client is None:
        api_key = settings.groq_api_key
        if not api_key:
            logger.error("GROQ_API_KEY environment variable is not set.")
            raise LLMUnavailableError
        _client = AsyncGroq(
            api_key=api_key.get_secret_value(),
            timeout=settings.groq_timeout_seconds,
            max_retries=settings.groq_max_retries,
        )
    return _client


def build_messages(
    system_prompt: str, history: list[ChatMessage]
) -> list[ChatCompletionMessageParam]:
    messages: list[ChatCompletionMessageParam] = [{"role": "system", "content": system_prompt}]
    for message in history:
        if message.role == "user":
            messages.append({"role": "user", "content": message.content})
        else:
            messages.append({"role": "assistant", "content": message.content})
    return messages


async def chat_completion(system_prompt: str, history: list[ChatMessage]) -> str:
    client = get_client()

    try:
        response = await client.chat.completions.create(
            model=settings.groq_model,
            max_tokens=settings.groq_max_tokens,
            temperature=settings.groq_temperature,
            messages=build_messages(system_prompt, history),
        )
    except GroqError as exc:
        logger.exception("Groq API call failed.")
        raise LLMUnavailableError from exc

    content = response.choices[0].message.content
    if not content or not content.strip():
        logger.warning("Groq returned an empty response.")
        return "Przepraszam, nie udało mi się wygenerować odpowiedzi."
    return str(content)
