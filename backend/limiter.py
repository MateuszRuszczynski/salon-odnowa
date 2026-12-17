import os

from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)


def per_ip_limit() -> str:
    return os.getenv("CHAT_RATE_LIMIT", "10/minute")


def daily_limit() -> str:
    return os.getenv("CHAT_DAILY_LIMIT", "500/day")


def everyone() -> str:
    return "global"
