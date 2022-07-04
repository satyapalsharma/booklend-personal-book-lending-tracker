from datetime import date, datetime
from sqlalchemy.orm import Session

from app.models.book import Book
from app.models.loan import Loan
from app.schemas.book import BookCreate, BookUpdate
from app.types.loan import LoanStatus
from app.lib.errors import NotFoundError, ConflictError, BadRequestError
from app.lib.logger import logger
from app.types.loan import LoanStatus


class BookService:
    def __init__(self, db: Session):
        self.db = db

    def create(self, book_in: BookCreate) -> Book:
        existing = (
            self.db.query(Book)
            .filter(Book.isbn == book_in.isbn, Book.isbn is not None)
            .first()
        )
        if existing:
            raise ConflictError(f"Book with ISBN {book_in.isbn} already exists")

        book = Book(**book_in.model_dump())
        self.db.add(book)
        self.db.commit()
        self.db.refresh(book)
        logger.info("Created book id=%s title=%s", book.id, book.title)
        return book

    def get(self, book_id: int) -> Book:
        book = self.db.query(Book).filter(Book.id == book_id).first()
        if not book:
            raise NotFoundError("Book", book_id)
        return book

    def get_detail(self, book_id: int) -> Book:
        book = self.get(book_id)
        active_loan = (
            self.db.query(Loan)
            .filter(Loan.book_id == book_id, Loan.status == LoanStatus.ACTIVE)
            .first()
        )
        book.current_loan = active_loan
        return book

    def list(self, skip: int = 0, limit: int = 100) -> tuple[list[Book], int]:
        query = self.db.query(Book)
        total = query.count()
        books = query.offset(skip).limit(limit).all()

        # Fetch active loans for the returned books
        book_ids = [book.id for book in books]
        active_loans_by_book_id: dict[int, Loan] = {}
        if book_ids:
            active_loans = (
                self.db.query(Loan)
                .filter(
                    Loan.book_id.in_(book_ids),
                    Loan.status == LoanStatus.ACTIVE,
                )
                .all()
            )
            active_loans_by_book_id = {loan.book_id: loan for loan in active_loans}

        # Attach active loan to each book for serialization
        for book in books:
            book.current_loan = active_loans_by_book_id.get(book.id)

        return books, total

    def update(self, book_id: int, book_in: BookUpdate) -> Book:
        book = self.get(book_id)
        update_data = book_in.model_dump(exclude_unset=True)

        if "isbn" in update_data and update_data["isbn"]:
            existing = (
                self.db.query(Book)
                .filter(Book.isbn == update_data["isbn"], Book.id != book_id)
                .first()
            )
            if existing:
                raise ConflictError(
                    f"Book with ISBN {update_data['isbn']} already exists"
                )

        for field, value in update_data.items():
            setattr(book, field, value)

        self.db.commit()
        self.db.refresh(book)
        logger.info("Updated book id=%s", book.id)
        return book

    def delete(self, book_id: int) -> None:
        book = self.get(book_id)
        active_loans = (
            self.db.query(Loan)
            .filter(Loan.book_id == book_id, Loan.status == "active")
            .count()
        )
        if active_loans > 0:
            raise BadRequestError(
                "Cannot delete book with active loans. Mark loans as returned first."
            )
        self.db.delete(book)
        self.db.commit()
        logger.info("Deleted book id=%s", book_id)
