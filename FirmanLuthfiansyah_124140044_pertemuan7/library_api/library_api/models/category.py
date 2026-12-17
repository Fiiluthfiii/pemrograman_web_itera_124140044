from sqlalchemy import Column, String, Text
from sqlalchemy.orm import relationship
from .base import BaseModel


class Category(BaseModel):
    """Kategori buku (sisi 'satu')."""
    __tablename__ = 'categories'

    name = Column(String(100), nullable=False, unique=True)
    description = Column(Text, nullable=True)

    books = relationship('Book', back_populates='category')

    def __repr__(self):
        return f"<Category(name='{self.name}')>"