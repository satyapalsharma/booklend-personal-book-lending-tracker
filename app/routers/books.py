from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.book import BookCreate, BookUpdate, BookResponse, PaginatedBooksResponse
from app.services.book_service import BookService
from app.lib.errors import NotFoundError, ConflictError, BadRequestError

router = APIRouter()


@router.post("/", response_model=BookResponse, status_code=201)
def create_book(
    book_in: BookCreate,
    db: Annotated[Session, Depends(get_db)],
):
    try:
        service = BookService(db)
        return service.create(book_in)
    except (NotFoundError, ConflictError, BadRequestError) as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.message)


@router.get("/{book_id}", response_model=BookResponse)
def get_book(
    book_id: int,
    db: Annotated[Session, Depends(get_db)],
):
    try:
        service = BookService(db)
        return service.get_detail(book_id)
    except NotFoundError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.message)


@router.get("/", response_model=PaginatedBooksResponse)
def list_books(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Annotated[Session, Depends(get_db)] = None,
):
    service = BookService(db)
    books, total = service.list(skip=skip, limit=limit)
    return PaginatedBooksResponse(items=books, total=total, skip=skip, limit=limit)


@router.patch("/{book_id}", response_model=BookResponse)
def update_book(
    book_id: int,
    book_in: BookUpdate,
    db: Annotated[Session, Depends(get_db)],
):
    try:
        service = BookService(db)
        return service.update(book_id, book_in)
    except (NotFoundError, ConflictError, BadRequestError) as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.message)


@router.post("/{book_id}/mark-lost", response_model=BookResponse)
def mark_book_as_lost(
    book_id: int,
    db: Annotated[Session, Depends(get_db)],
):
    try:
        service = BookService(db)
        return service.mark_as_lost(book_id)
    except (NotFoundError, BadRequestError) as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.message)


@router.delete("/{book_id}", status_code=204)
def delete_book(
    book_id: int,
    db: Annotated[Session, Depends(get_db)],
):
    try:
        service = BookService(db)
        service.delete(book_id)
    except (NotFoundError, ConflictError, BadRequestError) as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.message)
    return None
