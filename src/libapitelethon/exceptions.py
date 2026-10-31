class LibApiTelethonError(Exception):
    """Base exception for libapitelethon."""


class ApiTelethonHttpError(LibApiTelethonError):
    """Raised when the API returns an error."""


class IntegrationNotInstalledError(LibApiTelethonError):
    """Raised when the optional integration dependency is missing."""


# class UserNotFoundError(ApiTelethonHttpError):
#     """User not found."""