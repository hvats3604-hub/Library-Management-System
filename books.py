from file_handler import load_data, save_data, BOOK_FILE

class Library:
    def __init__(self):
        self.books = load_data(BOOK_FILE)
        if not self.books:
            self.books = {
                "python": 3,
                "java": 2,
                "data structures": 1
            }

    def display_books(self):
        print("\nAvailable Books:")
        for book, qty in self.books.items():
            print(f"{book.title()} - Quantity: {qty}")

    def is_available(self, book):
        return self.books.get(book.lower(), 0) > 0

    def issue_book(self, book):
        self.books[book] -= 1
        save_data(BOOK_FILE, self.books)

    def return_book(self, book):
        self.books[book] += 1
        save_data(BOOK_FILE, self.books)