import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

load_dotenv()

app = FastAPI(title="Odnowa API")

# ── CORS ──
# W produkcji zamień "*" na docelową domenę strony
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("ALLOWED_ORIGINS", "*").split(","),
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

# ── Routery ──
from backend.routers import chat, contact  # noqa: E402

app.include_router(contact.router, prefix="/api")
app.include_router(chat.router, prefix="/api")

# ── Frontend ──
# Strona powstaje po `npm run build` w web/. Bez buildu działa samo API.
if Path("web/dist/index.html").is_file():
    app.mount("/", StaticFiles(directory="web/dist", html=True), name="web")
