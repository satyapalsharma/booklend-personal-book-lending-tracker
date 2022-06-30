from datetime import date
from sqlalchemy import Column, Date, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Loan(Base):
    __tablename__ = "loans"

    id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("books.id"), nullable=False)
    borrower_name = Column(String, nullable=False)
    borrowed_at = Column(Date, nullable=False, default=date.today)
    due_date = Column(Date, nullable=False)
    returned_at = Column(Date, nullable=True)
    status = Column(String, nullable=False, default="active")

    book = relationship("Book", back_populates="loans")
