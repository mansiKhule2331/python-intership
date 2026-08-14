"""Global exception handling for consistent API error responses."""
import logging
from django.http import Http404
from django.core.exceptions import PermissionDenied, ValidationError as DjangoValidationError
from rest_framework.views import exception_handler
from rest_framework import exceptions as drf_exceptions
from rest_framework.response import Response
from rest_framework import status

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    """
    Wraps DRF's default exception handler to return a uniform error envelope:
    {
        "success": false,
        "message": "<human readable summary>",
        "errors": { ... field level errors ... },
        "status_code": <int>
    }
    """
    if isinstance(exc, DjangoValidationError):
        exc = drf_exceptions.ValidationError(exc.message_dict if hasattr(exc, "message_dict") else exc.messages)

    if isinstance(exc, Http404):
        exc = drf_exceptions.NotFound()

    if isinstance(exc, PermissionDenied):
        exc = drf_exceptions.PermissionDenied()

    response = exception_handler(exc, context)

    if response is not None:
        errors = response.data
        message = "Validation failed."
        if isinstance(errors, dict) and "detail" in errors:
            message = str(errors["detail"])
        elif isinstance(errors, list) and errors:
            message = str(errors[0])

        response.data = {
            "success": False,
            "message": message,
            "errors": errors if isinstance(errors, dict) else {"detail": errors},
            "status_code": response.status_code,
        }
        return response

    # Unhandled / unexpected exception -> log and return generic 500
    logger.exception("Unhandled exception: %s", exc)
    return Response(
        {
            "success": False,
            "message": "Internal server error. Please try again later.",
            "errors": {"detail": str(exc)} if exc else {},
            "status_code": status.HTTP_500_INTERNAL_SERVER_ERROR,
        },
        status=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )
