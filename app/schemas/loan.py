from datetime import date, datetime
from pydantic import BaseModel, Field

from app.types.loan import LoanStatus


class LoanBase(BaseModel):
    book_id: int = Field(..., gt=0)
    contact_id: int = Field(..., gt=0)
    due_at: date = Field(...)
    notes: str | None = Field(None, max_length=512)


class LoanCreate(LoanBase):
    loaned_at: date = Field(default_factory=date.today)


class LoanUpdate(BaseModel):
    due_at: date | None = None
    returned_at: date | None = None
    status: LoanStatus | None = None
    notes: str | None = Field(None, max_length=512)


class LoanResponse(LoanBase):
    id: int
    loaned_at: date
    returned_at: date | None = None
    status: LoanStatus
    created_at: datetime
    updated_at: datetime | None = None

    model_config = {"from_attributes": True}
