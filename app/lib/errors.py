class BookLendError(Exception):
    """Base exception for BookLend application."""

    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class NotFoundError(BookLendError):
    def __init__(self, resource: str, identifier: str | int):
        super().__init__(
            f"{resource} with id '{identifier}' not found",
            status_code=404,
        )


class ConflictError(BookLendError):
    def __init__(self, message: str):
        super().__init__(message, status_code=409)


class BadRequestError(BookLendError):
    def __init__(self, message: str):
        super().__init__(message, status_code=400)


class UnauthorizedError(BookLendError):
    def __init__(self, message: str = "Not authenticated"):
        super().__init__(message, status_code=401)
