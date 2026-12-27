from __future__ import annotations
from typing import Any, Literal

from aiohttp import ContentTypeError


class ApiTelethonErrorBase(Exception):
    """Base exception for libapitelethon."""

class ApiTelethonHTTPErrorBase(ApiTelethonErrorBase):
    """Base exception for the HTTP errors that returns from the requests to the API."""


class ApiTelethonValidationError(ApiTelethonHTTPErrorBase):
    """Raised when the API returns an error."""

    message: str

    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)

class ApiTelethonIntegrationError(ApiTelethonErrorBase):
    """Raised when the optional integration dependency is missing."""

    integration: Literal['telethon', 'aiogram']
    message: str

    def __init__(self, integration: Literal['telethon', 'aiogram']) -> None:
        self.integration = integration
        self.message = 'For integration with the ' + integration + ' download: \'pip install libapitelethon[' + integration + ']\''
        super().__init__(self.message, self.integration)

class ApiTelethonDataError(ApiTelethonHTTPErrorBase):
    """"""

    data: dict[str, Any]
    message: str = 'There\'s neither \'result\' nor any error param in request response'

    def __init__(self, data: dict[str, Any]) -> None:
        self.data = data
        super().__init__(self.message, self.data)

class ApiTelethonContentTypeError(ApiTelethonHTTPErrorBase, ContentTypeError):
    """"""


class ApiTelethonErrorHTTP(ApiTelethonHTTPErrorBase):
    """Same as the :class:`ApiTelethonHTTPErrorBase`. Created for backward compability."""

    error_code: int = -1
    error_message: str = 'Unknown error'

    def __init__(self, error_code: int = -1, error_message: str = 'Unknown error') -> None:
        self.error_code = error_code
        self.error_message = error_message
        super().__init__(self.error_message, self.error_code)