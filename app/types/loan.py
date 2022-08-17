from datetime import date
from enum import StrEnum


LoanId = int


class LoanStatus(StrEnum):
    ACTIVE = "active"
    RETURNED = "returned"
    OVERDUE = "overdue"


def days_between(start: date, end: date) -> int:
    return (end - start).days
