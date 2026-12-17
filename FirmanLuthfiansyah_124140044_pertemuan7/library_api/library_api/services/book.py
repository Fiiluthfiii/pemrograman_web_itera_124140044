from typing import List, Optional
from ..models.book import Book


class BookService:
    @staticmethod
    def get_all(dbsession) -> List[Book]:
        return dbsession.query(Book).order_by(Book.id).all()

    @staticmethod
    def get_by_id(dbsession, book_id: int) -> Optional[Book]:
        return dbsession.get(Book, book_id)

    @staticmethod
    def get_by_isbn(dbsession, isbn: str) -> Optional[Book]:
        return dbsession.query(Book).filter(Book.isbn == isbn).first()

    @staticmethod
    def create(dbsession, data: dict) -> Book:
        book = Book(**data)
        dbsession.add(book)
        dbsession.flush()
        return book

    @staticmethod
    def update(dbsession, book: Book, data: dict) -> Book:
        for field, value in data.items():
            setattr(book, field, value)
        dbsession.add(book)
        dbsession.flush()
        return book

    @staticmethod
    def delete(dbsession, book: Book) -> None:
        dbsession.delete(book)
        dbsession.flush()