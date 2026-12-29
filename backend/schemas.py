from typing import Annotated, Literal

from pydantic import BaseModel, Field, StringConstraints, model_validator

MAX_USER_CHARS = 1000
MAX_MESSAGE_CHARS = 4000
MAX_HISTORY_CHARS = 12000
MAX_MESSAGES = 10


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: Annotated[
        str,
        StringConstraints(strip_whitespace=True, min_length=1, max_length=MAX_MESSAGE_CHARS),
    ]


class ChatRequest(BaseModel):
    messages: list[ChatMessage] = Field(min_length=1, max_length=MAX_MESSAGES)

    @model_validator(mode="after")
    def check_history(self) -> ChatRequest:
        if self.messages[-1].role != "user":
            raise ValueError("The last message must come from the user.")
        if any(m.role == "user" and len(m.content) > MAX_USER_CHARS for m in self.messages):
            raise ValueError("A user message is too long.")
        if sum(len(m.content) for m in self.messages) > MAX_HISTORY_CHARS:
            raise ValueError("The conversation history is too long.")
        return self


class ChatResponse(BaseModel):
    reply: str


class ErrorResponse(BaseModel):
    detail: str
