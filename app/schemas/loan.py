from datetime import date
from pydantic import BaseModel


class LoanBase(BaseModel):
    book_id: int
    borrower_name: str
    borrowed_at: date
    due_date: date


class LoanCreate(LoanBase):
    pass


class LoanUpdate(BaseModel):
    borrower_name: str | None = None
    due_date: date | None = None
    returned_at: date | None = None
    status: str | None = None


class LoanResponse(LoanBase):
    id: int
    returned_at: date | None = None
    status: str

    model_config = {"from_attributes": True}
