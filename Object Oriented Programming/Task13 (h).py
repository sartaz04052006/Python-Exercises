class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.availability = True  # True means available, False means borrowed

    def borrow_book(self):
        """Borrow the book if it is available."""
        if self.availability:
            self.availability = False
            print(f"You have successfully borrowed '{self.title}'.")
        else:
            print(f"Sorry, '{self.title}' is currently unavailable (already borrowed).")

    def return_book(self):
        """Return the book to make it available again."""
        if not self.availability:
            self.availability = True
            print(f"Thank you for returning '{self.title}'. It is now available.")
        else:
            print(f"Error: '{self.title}' was not checked out.")

    def display_book_info(self):
        """Display the detailed information of the book."""
        status = "Available" if self.availability else "Borrowed"
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"ISBN: {self.isbn}")
        print(f"Status: {status}")
        print("-" * 30)

# Quick demonstration of the Book class
book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", "9780743273565")
book1.display_book_info()

# Try borrowing
book1.borrow_book()
book1.display_book_info()

# Try borrowing again
book1.borrow_book()

# Try returning
book1.return_book()
book1.display_book_info()

# Try returning again
book1.return_book()