"""
operations.py
Core classes and functions for the Mini Library Management System (OOP version).
Data structures used:
- books: dict (ISBN -> book details dict)
- members: list of dicts
- genres: tuple
"""

from typing import Dict, List, Optional, Tuple


# Genres stored as a tuple
GENRES: Tuple[str, ...] = ("Fiction", "Non-Fiction", "Sci-Fi", "Biography", "Fantasy", "Mystery", "History")


class Book:
    def __init__(self, isbn: str, title: str, author: str, genre: str, total_copies: int):
        if genre not in GENRES:
            raise ValueError(f"Genre '{genre}' not in allowed genres: {GENRES}")
        if total_copies < 0:
            raise ValueError("total_copies must be >= 0")
        self.isbn = isbn
        self.title = title
        self.author = author
        self.genre = genre
        self.total_copies = total_copies
        self.borrowed_count = 0  # how many copies currently borrowed

    @property
    def available_copies(self) -> int:
        return self.total_copies - self.borrowed_count

    def to_dict(self) -> Dict:
        return {
            "isbn": self.isbn,
            "title": self.title,
            "author": self.author,
            "genre": self.genre,
            "total_copies": self.total_copies,
            "borrowed_count": self.borrowed_count,
        }

    def __repr__(self):
        return f"<Book {self.isbn} '{self.title}' by {self.author} ({self.genre}) copies={self.total_copies} borrowed={self.borrowed_count}>"


class Member:
    def __init__(self, member_id: int, name: str, email: str):
        self.id = member_id
        self.name = name
        self.email = email
        self.borrowed_books: List[str] = []  # list of ISBNs

    def to_dict(self) -> Dict:
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "borrowed_books": list(self.borrowed_books),
        }

    def __repr__(self):
        return f"<Member {self.id} {self.name} email={self.email} borrowed={self.borrowed_books}>"


class Library:
    MAX_BORROW_PER_MEMBER = 3

    def __init__(self):
        # books: ISBN -> Book object
        self.books: Dict[str, Book] = {}
        # members: list of Member objects
        self.members: List[Member] = []

    # ---------- Book operations ----------
    def add_book(self, isbn: str, title: str, author: str, genre: str, total_copies: int) -> str:
        if isbn in self.books:
            return f"ERROR: ISBN {isbn} already exists."
        try:
            book = Book(isbn, title, author, genre, total_copies)
        except ValueError as e:
            return f"ERROR: {e}"
        self.books[isbn] = book
        return f"Book '{title}' added."

    def update_book(self, isbn: str, title: Optional[str] = None, author: Optional[str] = None,
                    genre: Optional[str] = None, total_copies: Optional[int] = None) -> str:
        if isbn not in self.books:
            return f"ERROR: ISBN {isbn} not found."
        book = self.books[isbn]
        if title:
            book.title = title
        if author:
            book.author = author
        if genre:
            if genre not in GENRES:
                return f"ERROR: Genre '{genre}' is invalid."
            book.genre = genre
        if total_copies is not None:
            if total_copies < book.borrowed_count:
                return f"ERROR: total_copies {total_copies} is less than currently borrowed copies {book.borrowed_count}."
            book.total_copies = total_copies
        return f"Book {isbn} updated."

    def delete_book(self, isbn: str) -> str:
        if isbn not in self.books:
            return f"ERROR: ISBN {isbn} not found."
        book = self.books[isbn]
        if book.borrowed_count > 0:
            return "ERROR: Cannot delete book while copies are borrowed."
        del self.books[isbn]
        return f"Book {isbn} deleted."

    def search_books(self, query: str) -> List[Dict]:
        q = query.lower().strip()
        results = []
        for book in self.books.values():
            if q in book.title.lower() or q in book.author.lower() or q == book.isbn.lower():
                results.append(book.to_dict())
        return results

    def get_book(self, isbn: str) -> Optional[Dict]:
        b = self.books.get(isbn)
        return b.to_dict() if b else None

    # ---------- Member operations ----------
    def add_member(self, member_id: int, name: str, email: str) -> str:
        if any(m.id == member_id for m in self.members):
            return f"ERROR: Member ID {member_id} already exists."
        member = Member(member_id, name, email)
        self.members.append(member)
        return f"Member {name} added."

    def update_member(self, member_id: int, name: Optional[str] = None, email: Optional[str] = None) -> str:
        m = self._find_member(member_id)
        if not m:
            return f"ERROR: Member ID {member_id} not found."
        if name:
            m.name = name
        if email:
            m.email = email
        return f"Member {member_id} updated."

    def delete_member(self, member_id: int) -> str:
        m = self._find_member(member_id)
        if not m:
            return f"ERROR: Member ID {member_id} not found."
        if m.borrowed_books:
            return "ERROR: Member has borrowed books; cannot delete."
        self.members.remove(m)
        return f"Member {member_id} deleted."

    def _find_member(self, member_id: int) -> Optional[Member]:
        for m in self.members:
            if m.id == member_id:
                return m
        return None

    # ---------- Borrow / Return ----------
    def borrow_book(self, member_id: int, isbn: str) -> str:
        m = self._find_member(member_id)
        if not m:
            return f"ERROR: Member ID {member_id} not found."
        if isbn not in self.books:
            return f"ERROR: Book ISBN {isbn} not found."
        book = self.books[isbn]
        if book.available_copies <= 0:
            return "ERROR: No available copies to borrow."
        if len(m.borrowed_books) >= self.MAX_BORROW_PER_MEMBER:
            return f"ERROR: Member {member_id} reached max borrow limit ({self.MAX_BORROW_PER_MEMBER})."
        # perform borrow
        book.borrowed_count += 1
        m.borrowed_books.append(isbn)
        return f"Member {member_id} borrowed '{book.title}'."

    def return_book(self, member_id: int, isbn: str) -> str:
        m = self._find_member(member_id)
        if not m:
            return f"ERROR: Member ID {member_id} not found."
        if isbn not in m.borrowed_books:
            return "ERROR: This member did not borrow this ISBN."
        if isbn not in self.books:
            m.borrowed_books.remove(isbn)
            return "Returned (book record missing)."
        book = self.books[isbn]
        book.borrowed_count -= 1
        m.borrowed_books.remove(isbn)
        return f"Member {member_id} returned '{book.title}'."

    # ---------- Helper / Display ----------
    def list_books(self) -> List[Dict]:
        return [b.to_dict() for b in self.books.values()]

    def list_members(self) -> List[Dict]:
        return [m.to_dict() for m in self.members]

    def __repr__(self):
        return f"<Library books={len(self.books)} members={len(self.members)}>"
