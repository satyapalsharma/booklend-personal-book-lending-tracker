from sqlalchemy import Column, Integer, String, Text, Enum as SQLEnum, DateTime
from sqlalchemy.sql import func

from app.database import Base
from app.types.book import BookStatus


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    author = Column(String(255), nullable=False, index=True)
    isbn = Column(String(20), unique=True, nullable=True)
    genre = Column(String(100), nullable=True)
    description = Column(Text, nullable=True)
    status = Column(SQLEnum(BookStatus), nullable=False, default=BookStatus.AVAILABLE)
    cover_image_url = Column(String(512), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
