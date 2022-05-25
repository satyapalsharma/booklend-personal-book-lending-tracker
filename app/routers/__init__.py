from fastapi import APIRouter

router = APIRouter()

from app.routers import books, loans  # noqa: E402, F401

router.include_router(books.router, prefix="/books", tags=["books"])
router.include_router(loans.router, prefix="/loans", tags=["loans"])
