from datetime import date, datetime
from sqlalchemy.orm import Session

from app.models.book import Book
from app.models.contact import Contact
from app.models.loan import Loan
from app.schemas.loan import LoanCreate, LoanUpdate
from app.types.loan import LoanStatus, days_between
from app.lib.errors import NotFoundError, ConflictError, BadRequestError
from app.lib.logger import logger


class LoanService:
    def __init__(self, db: Session):
        self.db = db

    def create(self, loan_in: LoanCreate) -> Loan:
        book = self.db.query(Book).filter(Book.id == loan_in.book_id).first()
        if not book:
            raise NotFoundError("Book", loan_in.book_id)

        contact = (
            self.db.query(Contact).filter(Contact.id == loan_in.contact_id).first()
        )
        if not contact:
            raise NotFoundError("Contact", loan_in.contact_id)

        if book.status != "available":
            raise ConflictError("Book is not available for loan")

        if loan_in.due_at <= loan_in.loaned_at:
            raise BadRequestError("due_at must be after loaned_at")

        loan = Loan(**loan_in.model_dump())
        book.status = "on_loan"
        self.db.add(loan)
        self.db.commit()
        self.db.refresh(loan)
        logger.info(
            "Created loan id=%s book_id=%s contact_id=%s",
            loan.id,
            loan.book_id,
            loan.contact_id,
        )
        return loan

    def get(self, loan_id: int) -> Loan:
        loan = self.db.query(Loan).filter(Loan.id == loan_id).first()
        if not loan:
            raise NotFoundError("Loan", loan_id)
        return loan

    def list_active(self, skip: int = 0, limit: int = 100) -> tuple[list[Loan], int]:
        query = self.db.query(Loan).filter(Loan.status == LoanStatus.ACTIVE)
        total = query.count()
        loans = query.offset(skip).limit(limit).all()
        return loans, total

    def list_overdue(self, skip: int = 0, limit: int = 100) -> tuple[list[Loan], int]:
        today = date.today()
        query = self.db.query(Loan).filter(
            Loan.status == LoanStatus.ACTIVE,
            Loan.due_at < today,
        )
        total = query.count()
        loans = query.offset(skip).limit(limit).all()
        return loans, total

    def mark_returned(self, loan_id: int, returned_at: date | None = None) -> Loan:
        loan = self.get(loan_id)
        if loan.status == LoanStatus.RETURNED:
            raise BadRequestError("Loan is already marked as returned")

        loan.status = LoanStatus.RETURNED
        loan.returned_at = returned_at or date.today()
        loan.book.status = "available"
        self.db.commit()
        self.db.refresh(loan)
        logger.info("Marked loan id=%s as returned", loan.id)
        return loan

    def update(self, loan_id: int, loan_in: LoanUpdate) -> Loan:
        loan = self.get(loan_id)
        update_data = loan_in.model_dump(exclude_unset=True)

        if "due_at" in update_data and update_data["due_at"]:
            if update_data["due_at"] <= loan.loaned_at:
                raise BadRequestError("due_at must be after loaned_at")

        for field, value in update_data.items():
            setattr(loan, field, value)

        self.db.commit()
        self.db.refresh(loan)
        logger.info("Updated loan id=%s", loan.id)
        return loan
