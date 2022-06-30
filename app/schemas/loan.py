from datetime import date
from pydantic import BaseModel


class LoanBase(BaseModel):
    book_id: int
    borrower_name: str
    due_date: date
    borrowed_at: date | None = None


class LoanCreate(LoanBase):
    pass


class LoanUpdate(BaseModel):
    book_id: int | None = None
    borrower_name: str | None = None
    due_date: date | None = None
    borrowed_at: date | None = None
    status: str | None = None
    returned_at: date | None = None


class LoanResponse(LoanBase):
    id: int
    status: str
    returned_at: date | None = None

    class Config:
        from_attributes = True
