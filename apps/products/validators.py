"""Product-specific validators."""
from django.core.exceptions import ValidationError
from django.utils import timezone


def validate_future_or_none(value):
    if value and value < timezone.now().date():
        raise ValidationError("Expiry date cannot be in the past.")
