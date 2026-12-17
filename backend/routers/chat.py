from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from backend.services.groq_client import chat_completion
from backend.services.rag import build_system_prompt

router = APIRouter()


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


@router.post("/chat", response_model=ChatResponse)
async def chat(payload: ChatRequest) -> ChatResponse:
    message = payload.message.strip()

    if not message:
        raise HTTPException(status_code=422, detail="Wiadomość nie może być pusta.")

    if len(message) > 1000:
        raise HTTPException(status_code=422, detail="Wiadomość jest za długa (max 1000 znaków).")

    system_prompt = build_system_prompt()
    reply = await chat_completion(system_prompt=system_prompt, user_message=message)

    return ChatResponse(reply=reply)
