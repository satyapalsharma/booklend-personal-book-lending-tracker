from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.loan import LoanCreate, LoanUpdate, LoanResponse, LoanWithBookResponse
from app.services.loan_service import LoanService
from app.lib.errors import NotFoundError, ConflictError, BadRequestError

router = APIRouter(prefix="/loans", tags=["loans"])


@router.post("/", response_model=LoanResponse, status_code=201)
def create_loan(
    loan_in: LoanCreate,
    db: Annotated[Session, Depends(get_db)],
):
    try:
        service = LoanService(db)
        return service.create(loan_in)
    except (NotFoundError, ConflictError, BadRequestError) as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.message)


@router.get("/{loan_id}", response_model=LoanResponse)
def get_loan(
    loan_id: int,
    db: Annotated[Session, Depends(get_db)],
):
    try:
        service = LoanService(db)
        return service.get(loan_id)
    except NotFoundError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.message)


@router.get("/active/", response_model=list[LoanWithBookResponse])
def list_active_loans(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Annotated[Session, Depends(get_db)] = None,
):
    service = LoanService(db)
    loans, _ = service.list_active(skip=skip, limit=limit)
    return loans


@router.get("/overdue/", response_model=list[LoanResponse])
def list_overdue_loans(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Annotated[Session, Depends(get_db)] = None,
):
    service = LoanService(db)
    loans, _ = service.list_overdue(skip=skip, limit=limit)
    return loans


@router.post("/{loan_id}/return", response_model=LoanResponse)
def mark_loan_returned(
    loan_id: int,
    db: Annotated[Session, Depends(get_db)],
):
    try:
        service = LoanService(db)
        return service.mark_returned(loan_id)
    except (NotFoundError, BadRequestError) as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.message)


@router.patch("/{loan_id}", response_model=LoanResponse)
def update_loan(
    loan_id: int,
    loan_in: LoanUpdate,
    db: Annotated[Session, Depends(get_db)],
):
    try:
        service = LoanService(db)
        return service.update(loan_id, loan_in)
    except (NotFoundError, ConflictError, BadRequestError) as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.message)
