from fastapi import APIRouter
from pydantic import BaseModel, EmailStr

router = APIRouter()


class ContactRequest(BaseModel):
    name: str
    phone: str = ""
    email: EmailStr | None = None
    message: str


class ContactResponse(BaseModel):
    ok: bool
    detail: str


@router.post("/contact", response_model=ContactResponse)
async def contact(payload: ContactRequest) -> ContactResponse:
    if not payload.name.strip():
        return ContactResponse(ok=False, detail="Podaj imię.")
    if not payload.message.strip():
        return ContactResponse(ok=False, detail="Wiadomość nie może być pusta.")

    print(
        f"[CONTACT] From: {payload.name} | "
        f"Phone: {payload.phone} | "
        f"Email: {payload.email} | "
        f"Message: {payload.message}"
    )

    return ContactResponse(ok=True, detail="Wiadomość odebrana.")
