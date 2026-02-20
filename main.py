class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True   # True means the book is available

    def borrow(self):
        """Mark the book as borrowed if available."""
        if self.available:
            self.available = False
            print(f'Book "{self.title}" has been borrowed.')
        else:
            print(f'Book "{self.title}" is already borrowed.')

    def return_book(self):
        """Mark the book as returned."""
        if not self.available:
            self.available = True
            print(f'Book "{self.title}" has been returned.')
        else:
            print(f'Book "{self.title}" was not borrowed.')

    def __str__(self):
        status = "Available" if self.available else "Borrowed"
        return f"{self.title} by {self.author} - {status}"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        """Add a Book object to the library."""
        self.books.append(book)
        print(f'Added "{book.title}" to library.')

    def search_by_title(self, title):
        """Search books by title."""
        results = [book for book in self.books if title.lower() in book.title.lower()]
        return results

    def search_by_author(self, author):
        """Search books by author."""
        results = [book for book in self.books if author.lower() in book.author.lower()]
        return results

    def borrow_book(self, title):
        """Borrow a book using its title."""
        for book in self.books:
            if book.title.lower() == title.lower():
                book.borrow()
                return
        print("Book not found.")

    def return_book(self, title):
        """Return a book using its title."""
        for book in self.books:
            if book.title.lower() == title.lower():
                book.return_book()
                return
        print("Book not found.")

    def show_all_books(self):
        """Display all books."""
        print("\nLibrary Collection:")
        for book in self.books:
            print(book)

# Create Library
library = Library()

# Create Book objects
book1 = Book("How to write clean codes in Python", "Collin  Akoja Nathaniels")
book2 = Book("Clean Code", "Robert C. Martin")
book3 = Book("Data Science Handbook", "Jake VanderPlas")
book4 = Book("Automate the Boring Stuff with Python", "Al Sweigart")
book5 = Book("Python Crash Course","Eric Matthes")
book6 = Book("Richest man in Babilon", "George Clason")

# Add books to library
library.add_book(book1)
library.add_book(book2)
library.add_book(book3)
library.add_book(book4)
library.add_book(book5)
library.add_book(book6)

# Show all books
library.show_all_books()

# Search by title
print("\nSearch by title 'Python':")
results = library.search_by_title("Python")
for book in results:
    print(book)

# Search by author
print("\nSearch by author 'Martin':")
results = library.search_by_author("Martin")
for book in results:
    print(book)

# To borrow a book
print("\nBorrowing 'Clean Code':")
library.borrow_book("Clean Code")

# Try borrowing again
library.borrow_book("Clean Code")

# if the nook was returned
print("\nReturning 'Clean Code':")
library.return_book("Clean Code")

# to display final result
library.show_all_books()
