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
    # Walidacja — imię i wiadomość są wymagane
    if not payload.name.strip():
        return ContactResponse(ok=False, detail="Podaj imię.")
    if not payload.message.strip():
        return ContactResponse(ok=False, detail="Wiadomość nie może być pusta.")

    # TODO: wysyłka e-mail (np. przez smtplib lub zewnętrzne API)
    # Na razie logujemy do konsoli
    print(
        f"[KONTAKT] Od: {payload.name} | "
        f"Tel: {payload.phone} | "
        f"Email: {payload.email} | "
        f"Wiad: {payload.message}"
    )

    return ContactResponse(ok=True, detail="Wiadomość odebrana.")
