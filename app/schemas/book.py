from pydantic import BaseModel


class BookBase(BaseModel):
    title: str
    author: str
    isbn: str


class BookCreate(BookBase):
    pass


class BookUpdate(BaseModel):
    title: str | None = None
    author: str | None = None
    isbn: str | None = None


class BookResponse(BookBase):
    id: int
    status: str

    model_config = {"from_attributes": True}
