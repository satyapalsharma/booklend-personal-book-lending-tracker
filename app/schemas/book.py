from pydantic import BaseModel


class BookBase(BaseModel):
    title: str
    author: str
    isbn: str
    genre: str
    cover_image_url: str | None = None


class BookCreate(BookBase):
    pass


class BookUpdate(BaseModel):
    title: str | None = None
    author: str | None = None
    isbn: str | None = None
    genre: str | None = None
    cover_image_url: str | None = None


class BookResponse(BookBase):
    id: int

    class Config:
        from_attributes = True
