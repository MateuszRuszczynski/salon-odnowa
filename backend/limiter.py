from slowapi import Limiter
from slowapi.util import get_remote_address

from backend.config import settings

limiter = Limiter(key_func=get_remote_address)


def per_ip_limit() -> str:
    return settings.chat_rate_limit


def daily_limit() -> str:
    return settings.chat_daily_limit


def everyone() -> str:
    return "global"
