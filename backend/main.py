import logging
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from backend.config import BASE_DIR, settings
from backend.errors import register_error_handlers
from backend.limiter import limiter
from backend.logging_config import setup_logging
from backend.routers import chat
from backend.services.prompt import build_system_prompt

WEB_DIST = BASE_DIR / "web" / "dist"
MAX_BODY_BYTES = 100_000

setup_logging()
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None]:
    build_system_prompt()
    if not settings.groq_api_key:
        logger.error("GROQ_API_KEY is not set: chat will return 503.")
    yield


app = FastAPI(title="Odnowa API", lifespan=lifespan, max_body_size=MAX_BODY_BYTES)

app.state.limiter = limiter
register_error_handlers(app)


app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)

app.include_router(chat.router, prefix="/api")

if (WEB_DIST / "index.html").is_file():
    app.mount("/", StaticFiles(directory=WEB_DIST, html=True), name="web")
