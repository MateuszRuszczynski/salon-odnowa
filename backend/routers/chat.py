from fastapi import APIRouter, Request

from backend.limiter import daily_limit, everyone, limiter, per_ip_limit
from backend.schemas import ChatRequest, ChatResponse, ErrorResponse
from backend.services.groq_client import chat_completion
from backend.services.prompt import build_system_prompt

router = APIRouter()


@router.post(
    "/chat",
    response_model=ChatResponse,
    responses={code: {"model": ErrorResponse} for code in (422, 429, 503)},
)
@limiter.limit(daily_limit, key_func=everyone)
@limiter.limit(per_ip_limit)
async def chat(request: Request, payload: ChatRequest) -> ChatResponse:
    system_prompt = build_system_prompt()
    reply = await chat_completion(system_prompt=system_prompt, history=payload.messages)

    return ChatResponse(reply=reply)
