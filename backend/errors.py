import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from slowapi.errors import RateLimitExceeded

from backend.content import contact

logger = logging.getLogger(__name__)

RATE_LIMIT_MESSAGE = f"Limit pytań na czacie został wyczerpany. Zadzwoń: {contact.phone}."
CHAT_UNAVAILABLE_MESSAGE = f"Czat jest chwilowo niedostępny. Zadzwoń: {contact.phone}."
INVALID_REQUEST_MESSAGE = (
    f"Nie udało się przetworzyć wiadomości. Skróć ją lub zadzwoń: {contact.phone}."
)


class LLMUnavailableError(Exception):
    pass


async def handle_rate_limit(request: Request, exc: Exception) -> JSONResponse:
    return JSONResponse(status_code=429, content={"detail": RATE_LIMIT_MESSAGE})


async def handle_llm_unavailable(request: Request, exc: Exception) -> JSONResponse:
    return JSONResponse(status_code=503, content={"detail": CHAT_UNAVAILABLE_MESSAGE})


async def handle_invalid_request(request: Request, exc: Exception) -> JSONResponse:
    if isinstance(exc, RequestValidationError):
        logger.info("Invalid request: %s", "; ".join(str(e["msg"]) for e in exc.errors()))
    return JSONResponse(status_code=422, content={"detail": INVALID_REQUEST_MESSAGE})


def register_error_handlers(app: FastAPI) -> None:
    app.add_exception_handler(RateLimitExceeded, handle_rate_limit)
    app.add_exception_handler(LLMUnavailableError, handle_llm_unavailable)
    app.add_exception_handler(RequestValidationError, handle_invalid_request)
