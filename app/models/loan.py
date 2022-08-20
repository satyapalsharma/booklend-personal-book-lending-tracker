from datetime import date
from sqlalchemy import Column, Integer, Date, ForeignKey, String, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.models import Base


class Loan(Base):
    __tablename__ = "loans"

    id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("books.id"), nullable=False)
    borrower_name = Column(String, nullable=False)
    loaned_at = Column(Date, nullable=False)
    due_at = Column(Date, nullable=False)
    returned_at = Column(Date, nullable=True)
    status = Column(String, nullable=False, default="active")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    book = relationship("Book", backref="loans")

    def __repr__(self):
        return f"<Loan(id={self.id}, book_id={self.book_id}, status={self.status})>"
