from sqlalchemy import Column, String, Float, Integer, ForeignKey
from sqlalchemy.orm import relationship
from .base import BaseModel


class Book(BaseModel):
    """Buku (sisi 'banyak'), punya foreign key ke categories."""
    __tablename__ = 'books'

    title = Column(String(150), nullable=False, index=True)
    author = Column(String(100), nullable=False)
    isbn = Column(String(20), unique=True, nullable=False)
    year = Column(Integer, nullable=True)
    price = Column(Float, nullable=False)
    stock = Column(Integer, nullable=False, default=0)
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=False)

    category = relationship('Category', back_populates='books')

    def __repr__(self):
        return f"<Book(title='{self.title}', isbn='{self.isbn}')>"