from typing import Annotated

from fastapi import APIRouter, Request
from pydantic import BaseModel, StringConstraints

from backend.limiter import daily_limit, everyone, limiter, per_ip_limit
from backend.services.groq_client import chat_completion
from backend.services.rag import build_system_prompt

router = APIRouter()


class ChatRequest(BaseModel):
    message: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=1000)]


class ChatResponse(BaseModel):
    reply: str


@router.post("/chat", response_model=ChatResponse)
@limiter.limit(daily_limit, key_func=everyone)
@limiter.limit(per_ip_limit)
async def chat(request: Request, payload: ChatRequest) -> ChatResponse:
    system_prompt = build_system_prompt()
    reply = await chat_completion(system_prompt=system_prompt, user_message=payload.message)

    return ChatResponse(reply=reply)
