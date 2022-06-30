from datetime import date
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.loan import LoanCreate, LoanResponse, LoanUpdate
from app.services.loan_service import LoanService

router = APIRouter(prefix="/loans", tags=["loans"])


@router.post("/", response_model=LoanResponse, status_code=status.HTTP_201_CREATED)
def create_loan(loan_in: LoanCreate, db: Session = Depends(get_db)):
    service = LoanService(db)
    loan = service.create(loan_in)
    return loan


@router.get("/{loan_id}", response_model=LoanResponse)
def get_loan(loan_id: int, db: Session = Depends(get_db)):
    service = LoanService(db)
    loan = service.get(loan_id)
    if not loan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Loan with id {loan_id} not found",
        )
    return loan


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
def mark_loan_returned(loan_id: int, returned_at: date | None = None, db: Session = Depends(get_db)):
    service = LoanService(db)
    loan = service.mark_returned(loan_id, returned_at)
    if not loan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Loan with id {loan_id} not found",
        )
    return loan


@router.put("/{loan_id}", response_model=LoanResponse)
def update_loan(loan_id: int, loan_in: LoanUpdate, db: Session = Depends(get_db)):
    service = LoanService(db)
    loan = service.update(loan_id, loan_in)
    if not loan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Loan with id {loan_id} not found",
        )
    return loan
