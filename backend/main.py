import logging
import os
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from backend.errors import register_error_handlers
from backend.limiter import limiter
from backend.logging_config import setup_logging
from backend.routers import chat, contact

load_dotenv()

setup_logging()
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None]:
    if not os.getenv("GROQ_API_KEY"):
        logger.error("GROQ_API_KEY is not set: chat will return 503.")
    yield


app = FastAPI(title="Odnowa API", lifespan=lifespan)

app.state.limiter = limiter
register_error_handlers(app)


DEFAULT_ORIGINS = "http://localhost:4321,http://127.0.0.1:8000"

app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("ALLOWED_ORIGINS", DEFAULT_ORIGINS).split(","),
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

app.include_router(contact.router, prefix="/api")
app.include_router(chat.router, prefix="/api")

if Path("web/dist/index.html").is_file():
    app.mount("/", StaticFiles(directory="web/dist", html=True), name="web")
