from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from slowapi.errors import RateLimitExceeded

RATE_LIMIT_MESSAGE = "Za dużo zapytań. Spróbuj za chwilę lub zadzwoń: 789 324 044."
CHAT_UNAVAILABLE_MESSAGE = "Czat jest chwilowo niedostępny. Zadzwoń: 789 324 044."


class LLMUnavailableError(Exception):
    pass


async def handle_rate_limit(request: Request, exc: Exception) -> JSONResponse:
    return JSONResponse(status_code=429, content={"detail": RATE_LIMIT_MESSAGE})


async def handle_llm_unavailable(request: Request, exc: Exception) -> JSONResponse:
    return JSONResponse(status_code=503, content={"detail": CHAT_UNAVAILABLE_MESSAGE})


def register_error_handlers(app: FastAPI) -> None:
    app.add_exception_handler(RateLimitExceeded, handle_rate_limit)
    app.add_exception_handler(LLMUnavailableError, handle_llm_unavailable)
