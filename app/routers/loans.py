from datetime import date
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.loan import LoanCreate, LoanUpdate, LoanResponse
from app.services.loan_service import LoanService

router = APIRouter(prefix="/loans", tags=["loans"])


@router.post("/", response_model=LoanResponse)
def create_loan(loan_in: LoanCreate, db: Session = Depends(get_db)):
    service = LoanService(db)
    return service.create(loan_in)


@router.get("/{loan_id}", response_model=LoanResponse)
def get_loan(loan_id: int, db: Session = Depends(get_db)):
    service = LoanService(db)
    return service.get(loan_id)


@router.get("/active", response_model=list[LoanResponse])
def list_active_loans(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    service = LoanService(db)
    loans, _ = service.list_active(skip=skip, limit=limit)
    return loans


@router.get("/overdue", response_model=list[LoanResponse])
def list_overdue_loans(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    service = LoanService(db)
    loans, _ = service.list_overdue(skip=skip, limit=limit)
    return loans


@router.post("/{loan_id}/return", response_model=LoanResponse)
def mark_loan_returned(
    loan_id: int,
    returned_at: date | None = None,
    db: Session = Depends(get_db),
):
    service = LoanService(db)
    return service.mark_returned(loan_id, returned_at)


@router.patch("/{loan_id}", response_model=LoanResponse)
def update_loan(loan_id: int, loan_in: LoanUpdate, db: Session = Depends(get_db)):
    service = LoanService(db)
    return service.update(loan_id, loan_in)
