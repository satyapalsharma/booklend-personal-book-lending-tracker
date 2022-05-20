from datetime import datetime
from pydantic import BaseModel, Field

from app.types.book import BookStatus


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


class BookResponse(BookBase):
    id: int
    status: BookStatus
    created_at: datetime
    updated_at: datetime | None = None

    model_config = {"from_attributes": True}
