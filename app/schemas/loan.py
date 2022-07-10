from datetime import date, datetime
from pydantic import BaseModel, Field

from app.types.loan import LoanStatus
from app.schemas.book import BookResponse


class LoanBase(BaseModel):
    book_id: int = Field(..., gt=0)
    borrower_name: str = Field(..., min_length=1, max_length=255)
    borrower_contact: str | None = Field(None, max_length=255)
    loaned_at: date
    due_at: date = Field(...)
    notes: str | None = Field(None, max_length=512)


class LoanCreate(LoanBase):
    pass


class LoanUpdate(BaseModel):
    borrower_name: str | None = Field(None, min_length=1, max_length=255)
    borrower_contact: str | None = Field(None, max_length=255)
    due_at: date | None = None
    returned_at: date | None = None
    status: LoanStatus | None = None
    notes: str | None = Field(None, max_length=512)


class LoanResponse(LoanBase):
    id: int
    returned_at: date | None = None
    status: LoanStatus
    created_at: datetime
    updated_at: datetime | None = None

    model_config = {"from_attributes": True}


class LoanWithBookResponse(LoanResponse):
    book: BookResponse
