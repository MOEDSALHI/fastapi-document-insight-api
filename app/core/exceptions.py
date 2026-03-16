class AppError(Exception):
    """Base application exception."""


class LLMConnectionError(AppError):
    """Raised when the LLM provider cannot be reached."""


class LLMResponseFormatError(AppError):
    """Raised when the LLM response is invalid or cannot be parsed."""


class DocumentTooLongError(AppError):
    """Raised when the input document exceeds the allowed size."""