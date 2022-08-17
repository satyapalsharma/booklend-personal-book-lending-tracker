from enum import StrEnum


BookId = int


class BookStatus(StrEnum):
    AVAILABLE = "available"
    BORROWED = "borrowed"
    RESERVED = "reserved"
