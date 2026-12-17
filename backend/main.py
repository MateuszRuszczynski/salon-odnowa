from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from dotenv import load_dotenv
import os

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
from backend.routers import contact, chat  # noqa: E402

app.include_router(contact.router, prefix="/api")
app.include_router(chat.router, prefix="/api")

# ── Frontend ──
app.mount("/assets", StaticFiles(directory="frontend/assets"), name="assets")
app.mount("/css", StaticFiles(directory="frontend/css"), name="css")
app.mount("/js", StaticFiles(directory="frontend/js"), name="js")

@app.get("/", include_in_schema=False)
async def serve_index():
    return FileResponse("frontend/index.html")
