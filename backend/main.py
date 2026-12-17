import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from slowapi.errors import RateLimitExceeded

from backend.limiter import limiter
from backend.routers import chat, contact

load_dotenv()

app = FastAPI(title="Odnowa API")

app.state.limiter = limiter


@app.exception_handler(RateLimitExceeded)
async def rate_limit_exceeded(request: Request, exc: RateLimitExceeded) -> JSONResponse:
    return JSONResponse(
        status_code=429,
        content={"detail": "Za dużo zapytań. Spróbuj za chwilę lub zadzwoń: 789 324 044."},
    )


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
