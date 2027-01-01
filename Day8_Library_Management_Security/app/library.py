"""Minimal, validated Library Management System domain logic."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Book:
    book_id: int
    title: str
    author: str
    available: bool = True


class Library:
    def __init__(self):
        self._books: dict[int, Book] = {}

    def add_book(self, book_id: int, title: str, author: str) -> Book:
        if isinstance(book_id, bool) or not isinstance(book_id, int) or book_id <= 0:
            raise ValueError("book_id must be a positive integer")
        if book_id in self._books:
            raise ValueError("book_id already exists")
        title = self._clean_text(title, "title")
        author = self._clean_text(author, "author")
        book = Book(book_id, title, author)
        self._books[book_id] = book
        return book

    def get_book(self, book_id: int) -> Book:
        if isinstance(book_id, bool) or not isinstance(book_id, int) or book_id <= 0:
            raise ValueError("book_id must be a positive integer")
        try:
            return self._books[book_id]
        except KeyError as exc:
            raise KeyError("book not found") from exc

    def borrow_book(self, book_id: int) -> Book:
        book = self.get_book(book_id)
        if not book.available:
            raise ValueError("book is already borrowed")
        updated = Book(book.book_id, book.title, book.author, False)
        self._books[book_id] = updated
        return updated

    def return_book(self, book_id: int) -> Book:
        book = self.get_book(book_id)
        if book.available:
            raise ValueError("book is already available")
        updated = Book(book.book_id, book.title, book.author, True)
        self._books[book_id] = updated
        return updated

    def list_books(self) -> tuple[Book, ...]:
        return tuple(self._books[key] for key in sorted(self._books))

    @staticmethod
    def _clean_text(value: str, field: str) -> str:
        if not isinstance(value, str):
            raise ValueError(f"{field} must be text")
        cleaned = value.strip()
        if not cleaned:
            raise ValueError(f"{field} cannot be empty")
        if len(cleaned) > 200:
            raise ValueError(f"{field} cannot exceed 200 characters")
        if any(ord(char) < 32 for char in cleaned):
            raise ValueError(f"{field} contains control characters")
        return cleaned
