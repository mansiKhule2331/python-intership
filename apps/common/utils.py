"""Miscellaneous shared helper functions."""
import random
import string
from datetime import datetime


def generate_order_number() -> str:
    """Generates a human-friendly, unique-enough order number, e.g. ORD-20260726-4F8K2Q."""
    date_part = datetime.utcnow().strftime("%Y%m%d")
    random_part = "".join(random.choices(string.ascii_uppercase + string.digits, k=6))
    return f"ORD-{date_part}-{random_part}"


def generate_otp(length: int = 6) -> str:
    """Generates a numeric OTP for password reset flows."""
    return "".join(random.choices(string.digits, k=length))
