"""
tests.py
Unit tests for the library system.
Run: python -m unittest tests.py
"""

import unittest
from operations import Library

class TestLibraryOperations(unittest.TestCase):
    def setUp(self):
        self.lib = Library()
        self.lib.add_book("B1", "Title1", "Author1", "Fiction", 2)
        self.lib.add_book("B2", "Title2", "Author2", "Non-Fiction", 1)
        self.lib.add_member(1, "Alice", "alice@example.com")
        self.lib.add_member(2, "Bob", "bob@example.com")

    def test_add_duplicate_isbn(self):
        r = self.lib.add_book("B1", "NewTitle", "NewAuth", "Fiction", 1)
        self.assertTrue("ERROR" in r)

    def test_borrow_when_no_copies(self):
        self.lib.borrow_book(1, "B2")
        res = self.lib.borrow_book(2, "B2")
        self.assertTrue("ERROR" in res)

    def test_borrow_more_than_max(self):
        self.lib.add_book("B3", "T3", "A3", "Fiction", 1)
        self.lib.add_book("B4", "T4", "A4", "Fiction", 1)
        self.lib.borrow_book(1, "B1")
        self.lib.borrow_book(1, "B2")
        self.lib.borrow_book(1, "B3")
        res = self.lib.borrow_book(1, "B4")
        self.assertTrue("ERROR" in res)

    def test_return_book(self):
        self.lib.borrow_book(1, "B1")
        res = self.lib.return_book(1, "B1")
        self.assertTrue("returned" in res or "Returned" in res)

    def test_delete_book_prevented_if_borrowed(self):
        self.lib.borrow_book(1, "B1")
        res = self.lib.delete_book("B1")
        self.assertTrue("ERROR" in res)

if __name__ == "__main__":
    unittest.main()
