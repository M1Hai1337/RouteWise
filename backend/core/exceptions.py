"""Shared exceptions and the DRF exception handler (one JSON error shape)."""

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import exception_handler as drf_exception_handler


class ApplicationError(Exception):
    """Expected business error, returned to the client as 400."""

    status_code = status.HTTP_400_BAD_REQUEST

    def __init__(self, message: str, extra: dict | None = None):
        super().__init__(message)
        self.message = message
        self.extra = extra or {}


class ExternalServiceError(ApplicationError):
    """A third-party API (routing/weather/geocoding) failed or timed out."""

    status_code = status.HTTP_502_BAD_GATEWAY


def exception_handler(exc, context):
    if isinstance(exc, ApplicationError):
        return Response(
            {"error": {"message": exc.message, "extra": exc.extra}},
            status=exc.status_code,
        )

    response = drf_exception_handler(exc, context)
    if response is not None:
        response.data = {"error": {"message": "Invalid request", "extra": response.data}}
    return response
