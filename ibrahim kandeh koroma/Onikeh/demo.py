"""
demo.py
Demo script showing how the library operations work.
Run: python demo.py
"""

from operations import Library, GENRES

def pretty_print_list(title, items):
    print(f"\n=== {title} ===")
    for i, it in enumerate(items, start=1):
        print(i, it)

def main():
    lib = Library()

    # Add some books
    print(lib.add_book("9780132350884", "Clean Code", "Robert C. Martin", "Non-Fiction", 3))
    print(lib.add_book("9780201616224", "The Pragmatic Programmer", "Andrew Hunt", "Non-Fiction", 2))
    print(lib.add_book("9780262033848", "Introduction to Algorithms", "CLRS", "Non-Fiction", 1))
    # Try invalid genre
    print(lib.add_book("1111111111111", "Weird Genre Book", "Someone", "Romance", 1))

    # Add members
    print(lib.add_member(1, "Alice", "alice@example.com"))
    print(lib.add_member(2, "Bob", "bob@example.com"))

    # Search books
    found = lib.search_books("programmer")
    pretty_print_list("Search results for 'programmer'", found)

    # Borrow books
    print(lib.borrow_book(1, "9780132350884"))
    print(lib.borrow_book(1, "9780201616224"))
    print(lib.borrow_book(1, "9780262033848"))
    print(lib.borrow_book(1, "9780132350884"))  # should fail

    # Bob tries unavailable book
    print(lib.borrow_book(2, "9780262033848"))

    # Return a book
    print(lib.return_book(1, "9780132350884"))

    # Now Bob can borrow CLRS
    print(lib.borrow_book(2, "9780262033848"))

    # List all
    pretty_print_list("All books", lib.list_books())
    pretty_print_list("All members", lib.list_members())

    # Try delete borrowed book
    print(lib.delete_book("9780201616224"))

if __name__ == "__main__":
    main()
