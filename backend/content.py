from pathlib import Path

from pydantic import BaseModel, Field, TypeAdapter

DATA_DIR = Path(__file__).resolve().parent / "data"


class Contact(BaseModel):
    phone: str = Field(pattern=r"^\d{3} \d{3} \d{3}$")


class PriceItem(BaseModel):
    name: str
    price: str
    note: str | None = None


class PriceCategory(BaseModel):
    id: str
    label: str
    items: list[PriceItem]


class FaqEntry(BaseModel):
    q: str
    a: str


def read_data(name: str) -> str:
    path = DATA_DIR / name
    if not path.exists():
        raise FileNotFoundError(f"Knowledge base file not found: {path}")
    return path.read_text(encoding="utf-8")


def load_pricing() -> list[PriceCategory]:
    return TypeAdapter(list[PriceCategory]).validate_json(read_data("pricing.json"))


def load_faq() -> list[FaqEntry]:
    return TypeAdapter(list[FaqEntry]).validate_json(read_data("faq.json"))


contact = Contact.model_validate_json(read_data("contact.json"))
