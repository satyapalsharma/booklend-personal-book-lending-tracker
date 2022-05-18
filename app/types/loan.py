from enum import StrEnum
from datetime import date


class LoanStatus(StrEnum):
    ACTIVE = "active"
    RETURNED = "returned"
    OVERDUE = "overdue"


LoanId = int


def days_between(start: date, end: date) -> int:
    """Calculate days between two dates, inclusive of start, exclusive of end."""
    return (end - start).days
