from sqlalchemy.orm import declarative_base

Base = declarative_base()

from app.models.book import Book
from app.models.contact import Contact
from app.models.loan import Loan

__all__ = ["Base", "Book", "Contact", "Loan"]
