from datetime import date
from sqlalchemy.orm import Session

from app.models.loan import Loan
from app.models.book import Book
from app.schemas.loan import LoanCreate, LoanUpdate
from app.lib.errors import NotFoundError, ConflictError, BadRequestError
from app.types.loan import LoanStatus, days_between


class LoanService:
    def __init__(self, db: Session):
        self.db = db

    def create(self, loan_in: LoanCreate) -> Loan:
        book = self.db.query(Book).filter(Book.id == loan_in.book_id).first()
        if not book:
            raise NotFoundError("Book", loan_in.book_id)
        if book.status != "available":
            raise ConflictError("Book is not available for loan")

        loan = Loan(**loan_in.model_dump())
        book.status = "borrowed"
        self.db.add(loan)
        self.db.commit()
        self.db.refresh(loan)
        return loan

    def get(self, loan_id: int) -> Loan:
        loan = self.db.query(Loan).filter(Loan.id == loan_id).first()
        if not loan:
            raise NotFoundError("Loan", loan_id)
        return loan

    def list_active(self, skip: int = 0, limit: int = 100) -> tuple[list[Loan], int]:
        total = self.db.query(Loan).filter(Loan.status == LoanStatus.ACTIVE).count()
        loans = (
            self.db.query(Loan)
            .filter(Loan.status == LoanStatus.ACTIVE)
            .offset(skip)
            .limit(limit)
            .all()
        )
        return loans, total

    def list_overdue(self, skip: int = 0, limit: int = 100) -> tuple[list[Loan], int]:
        today = date.today()
        total = (
            self.db.query(Loan)
            .filter(Loan.status == LoanStatus.ACTIVE, Loan.due_date < today)
            .count()
        )
        loans = (
            self.db.query(Loan)
            .filter(Loan.status == LoanStatus.ACTIVE, Loan.due_date < today)
            .offset(skip)
            .limit(limit)
            .all()
        )
        return loans, total

    def mark_returned(self, loan_id: int, returned_at: date | None = None) -> Loan:
        loan = self.get(loan_id)
        if loan.status == LoanStatus.RETURNED:
            raise BadRequestError("Loan is already marked as returned")

        loan.returned_at = returned_at or date.today()
        loan.status = LoanStatus.RETURNED

        book = self.db.query(Book).filter(Book.id == loan.book_id).first()
        if book:
            book.status = "available"

        self.db.commit()
        self.db.refresh(loan)
        return loan

    def update(self, loan_id: int, loan_in: LoanUpdate) -> Loan:
        loan = self.get(loan_id)
        update_data = loan_in.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(loan, key, value)
        self.db.commit()
        self.db.refresh(loan)
        return loan
