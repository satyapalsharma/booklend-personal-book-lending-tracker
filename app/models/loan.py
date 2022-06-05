from datetime import date
from sqlalchemy import Column, Integer, String, Date, Enum as SQLEnum, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base
from app.types.loan import LoanStatus


class Loan(Base):
    __tablename__ = "loans"

    id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("books.id"), nullable=False)
    contact_id = Column(Integer, ForeignKey("contacts.id"), nullable=False)
    loaned_at = Column(Date, nullable=False, server_default=func.current_date())
    due_at = Column(Date, nullable=False)
    returned_at = Column(Date, nullable=True)
    status = Column(SQLEnum(LoanStatus), nullable=False, default=LoanStatus.ACTIVE)
    notes = Column(String(512), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    book = relationship("Book", backref="loans")
    contact = relationship("Contact", backref="loans")
