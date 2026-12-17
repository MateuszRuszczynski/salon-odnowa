import logging
import os

from groq import AsyncGroq, GroqError
from groq.types.chat import ChatCompletionMessageParam

from backend.errors import LLMUnavailableError
from backend.schemas import ChatMessage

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
            model=MODEL,
            max_tokens=MAX_TOKENS,
            temperature=TEMPERATURE,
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
