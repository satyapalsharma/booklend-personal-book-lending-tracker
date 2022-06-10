from datetime import date
from sqlalchemy import Column, Integer, Date, ForeignKey, String, Enum
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()


class Loan(Base):
    __tablename__ = "loans"

    id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("books.id"), nullable=False)
    borrower_name = Column(String, nullable=False)
    borrowed_at = Column(Date, nullable=False)
    due_date = Column(Date, nullable=False)
    returned_at = Column(Date, nullable=True)
    status = Column(String, nullable=False, default="active")

    book = relationship("Book", backref="loans")

    def __repr__(self):
        return f"<Loan(id={self.id}, book_id={self.book_id}, status={self.status})>"
