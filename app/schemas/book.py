from datetime import date, datetime
from pydantic import BaseModel, Field

from app.types.book import BookStatus
from app.types.loan import LoanStatus


class BookBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    author: str = Field(..., min_length=1, max_length=255)
    isbn: str | None = Field(None, max_length=20)
    genre: str | None = Field(None, max_length=100)
    description: str | None = None
    cover_image_url: str | None = Field(None, max_length=512)


class BookCreate(BookBase):
    status: BookStatus = BookStatus.AVAILABLE


class BookUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=255)
    author: str | None = Field(None, min_length=1, max_length=255)
    isbn: str | None = Field(None, max_length=20)
    genre: str | None = Field(None, max_length=100)
    description: str | None = None
    status: BookStatus | None = None
    cover_image_url: str | None = Field(None, max_length=512)


class BookLoanSummary(BaseModel):
    id: int
    borrower_name: str
    borrower_contact: str | None = None
    loaned_at: date
    due_at: date
    status: LoanStatus
    returned_at: date | None = None

    model_config = {"from_attributes": True}


class BookResponse(BookBase):
    id: int
    status: BookStatus
    current_loan: BookLoanSummary | None = None
    created_at: datetime
    updated_at: datetime | None = None

    model_config = {"from_attributes": True}
