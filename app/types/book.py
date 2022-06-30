from enum import StrEnum


class BookStatus(StrEnum):
    AVAILABLE = "available"
    CHECKED_OUT = "checked_out"
    RESERVED = "reserved"
