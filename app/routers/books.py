from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.book import BookCreate, BookUpdate, BookResponse
from app.services.book_service import BookService

router = APIRouter(prefix="/books", tags=["books"])


@router.post("/", response_model=BookResponse, status_code=201)
def create_book(book_in: BookCreate, db: Session = Depends(get_db)):
    service = BookService(db)
    return service.create(book_in)


@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    service = BookService(db)
    return service.get(book_id)


@router.get("/", response_model=list[BookResponse])
def list_books(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    service = BookService(db)
    books, _ = service.list(skip=skip, limit=limit)
    return books


@router.patch("/{book_id}", response_model=BookResponse)
def update_book(book_id: int, book_in: BookUpdate, db: Session = Depends(get_db)):
    service = BookService(db)
    return service.update(book_id, book_in)


@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    service = BookService(db)
    service.delete(book_id)
    return {"message": "Book deleted successfully"}
