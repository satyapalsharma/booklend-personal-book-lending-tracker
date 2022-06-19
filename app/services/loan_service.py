from datetime import date
from sqlalchemy.orm import Session

from app.models.book import Book
from app.models.loan import Loan
from app.schemas.loan import LoanCreate, LoanUpdate
from app.types.loan import LoanStatus, days_between


class LoanService:
    def __init__(self, db: Session):
        self.db = db

    def create(self, loan_in: LoanCreate) -> Loan:
        loan = Loan(
            book_id=loan_in.book_id,
            borrower_name=loan_in.borrower_name,
            borrowed_at=loan_in.borrowed_at or date.today(),
            due_date=loan_in.due_date,
            status=LoanStatus.ACTIVE,
        )
        self.db.add(loan)
        self.db.commit()
        self.db.refresh(loan)
        return loan

    def get(self, loan_id: int) -> Loan | None:
        return self.db.query(Loan).filter(Loan.id == loan_id).first()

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

    def mark_returned(self, loan_id: int, returned_at: date | None = None) -> Loan | None:
        loan = self.get(loan_id)
        if not loan:
            return None
        loan.status = LoanStatus.RETURNED
        loan.returned_at = returned_at or date.today()
        self.db.commit()
        self.db.refresh(loan)
        return loan

    def update(self, loan_id: int, loan_in: LoanUpdate) -> Loan | None:
        loan = self.get(loan_id)
        if not loan:
            return None
        update_data = loan_in.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(loan, field, value)
        self.db.commit()
        self.db.refresh(loan)
        return loan
