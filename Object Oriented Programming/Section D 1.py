class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_available = True

class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book):
        if book.book_id in self.books:
            print(f"Book ID {book.book_id} already exists in the library.")
        else:
            self.books[book.book_id] = book
            print(f"Book Added Successfully: '{book.title}' by {book.author}")

    def display_books(self):
        print("\n--- Current Book Collection ---")
        if not self.books:
            print("The library is currently empty.")
            return
        for book in self.books.values():
            status = "Available" if book.is_available else "Borrowed"
            print(f"ID: {book.book_id} | Title: '{book.title}' | Author: {book.author} | Status: {status}")
        print("-------------------------------\n")

    def borrow_book(self, book_id):
        if book_id not in self.books:
            print(f"Error: Book with ID {book_id} does not exist in this library.")
            return
        
        book = self.books[book_id]
        if book.is_available:
            book.is_available = False
            print(f"Success: You have borrowed '{book.title}'.")
        else:
            print(f"Failure: '{book.title}' is already borrowed by someone else.")

    def return_book(self, book_id):
        if book_id not in self.books:
            print(f"Error: Book with ID {book_id} does not belong to this library.")
            return
        
        book = self.books[book_id]
        if not book.is_available:
            book.is_available = True
            print(f"Success: '{book.title}' has been returned to the library.")
        else:
            print(f"Failure: '{book.title}' was not borrowed and is already in the library.")

# --- Demonstration ---
# Create library instance
my_library = Library()

# Create 5 book objects
b1 = Book("B101", "To Kill a Mockingbird", "Harper Lee")
b2 = Book("B102", "1984", "George Orwell")
b3 = Book("B103", "The Great Gatsby", "F. Scott Fitzgerald")
b4 = Book("B104", "Moby Dick", "Herman Melville")
b5 = Book("B105", "The Catcher in the Rye", "J.D. Salinger")

# Add books to the library
print("=== Adding Books ===")
my_library.add_book(b1)
my_library.add_book(b2)
my_library.add_book(b3)
my_library.add_book(b4)
my_library.add_book(b5)

# Display initial catalog
my_library.display_books()

# Demonstrate borrowing
print("=== Borrowing Books ===")
my_library.borrow_book("B102")  # Borrow 1984 (Should succeed)
my_library.borrow_book("B102")  # Try borrowing 1984 again (Should fail)

# Display status after borrowing
my_library.display_books()

# Demonstrate returning
print("=== Returning Books ===")
my_library.return_book("B102")  # Return 1984 (Should succeed)
my_library.return_book("B102")  # Try returning 1984 again (Should fail)
my_library.return_book("B103")  # Try returning an unborrowed book (Should fail)
