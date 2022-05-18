from enum import StrEnum


class BookStatus(StrEnum):
    AVAILABLE = "available"
    ON_LOAN = "on_loan"
    LOST = "lost"
    DONATED = "donated"


BookId = int
