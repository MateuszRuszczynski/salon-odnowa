import logging

from groq import AsyncGroq, AuthenticationError, GroqError, omit
from groq.types.chat import ChatCompletion, ChatCompletionMessageParam

from backend.config import settings
from backend.content import contact
from backend.errors import LLMUnavailableError
from backend.schemas import ChatMessage

logger = logging.getLogger(__name__)

EMPTY_REPLY_MESSAGE = "Przepraszam, nie udało mi się wygenerować odpowiedzi."
TRUNCATED_REPLY_SUFFIX = f"Po szczegóły zadzwoń: {contact.phone}."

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


async def request_completion(
    client: AsyncGroq, model: str, messages: list[ChatCompletionMessageParam]
) -> ChatCompletion:
    return await client.chat.completions.create(
        model=model,
        max_completion_tokens=settings.groq_max_tokens,
        temperature=settings.groq_temperature,
        reasoning_effort=settings.groq_reasoning_effort or omit,
        messages=messages,
    )


async def request_with_fallback(messages: list[ChatCompletionMessageParam]) -> ChatCompletion:
    client = get_client()
    fallback = settings.groq_fallback_model
    if not fallback:
        return await request_completion(client, settings.groq_model, messages)

    try:
        primary = client.with_options(max_retries=0)
        return await request_completion(primary, settings.groq_model, messages)
    except AuthenticationError:
        raise
    except GroqError as exc:
        logger.warning("Primary model failed with %s, using the fallback.", type(exc).__name__)
        return await request_completion(client, fallback, messages)


async def chat_completion(system_prompt: str, history: list[ChatMessage]) -> str:
    try:
        response = await request_with_fallback(build_messages(system_prompt, history))
    except GroqError as exc:
        logger.exception("Groq API call failed.")
        raise LLMUnavailableError from exc

    if not response.choices:
        logger.error("Groq returned no choices.")
        raise LLMUnavailableError

    choice = response.choices[0]
    content = choice.message.content
    if not content or not content.strip():
        logger.warning("Groq returned an empty response.")
        return EMPTY_REPLY_MESSAGE
    if choice.finish_reason == "length":
        logger.warning("Groq reply was cut off at the token limit.")
        return f"{content.rstrip()}… {TRUNCATED_REPLY_SUFFIX}"
    return str(content)
