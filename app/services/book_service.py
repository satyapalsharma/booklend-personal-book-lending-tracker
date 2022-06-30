from sqlalchemy.orm import Session

from app.models.book import Book
from app.schemas.book import BookCreate, BookUpdate


class BookService:
    def __init__(self, db: Session):
        self.db = db

    def create(self, book_in: BookCreate) -> Book:
        book = Book(
            title=book_in.title,
            author=book_in.author,
            isbn=book_in.isbn,
            genre=book_in.genre,
            cover_image_url=book_in.cover_image_url,
        )
        self.db.add(book)
        self.db.commit()
        self.db.refresh(book)
        return book

    def get(self, book_id: int) -> Book | None:
        return self.db.query(Book).filter(Book.id == book_id).first()

    def list(self, skip: int = 0, limit: int = 100) -> tuple[list[Book], int]:
        total = self.db.query(Book).count()
        books = self.db.query(Book).offset(skip).limit(limit).all()
        return books, total

    def update(self, book_id: int, book_in: BookUpdate) -> Book | None:
        book = self.get(book_id)
        if not book:
            return None
        update_data = book_in.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(book, field, value)
        self.db.commit()
        self.db.refresh(book)
        return book

    def delete(self, book_id: int) -> bool:
        book = self.get(book_id)
        if not book:
            return False
        self.db.delete(book)
        self.db.commit()
        return True
