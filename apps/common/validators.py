"""Shared field-level validators used by multiple apps."""
import re
from django.core.exceptions import ValidationError


def validate_phone_number(value: str) -> None:
    """Validates E.164-ish phone numbers (10-15 digits, optional leading +)."""
    if not re.match(r"^\+?\d{10,15}$", value):
        raise ValidationError("Enter a valid phone number (10-15 digits, optional leading '+').")


def validate_positive_price(value) -> None:
    if value < 0:
        raise ValidationError("Price cannot be negative.")


def validate_percentage(value) -> None:
    if value < 0 or value > 100:
        raise ValidationError("Value must be between 0 and 100.")
