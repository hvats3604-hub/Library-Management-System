from datetime import datetime
from file_handler import load_data, save_data, ISSUE_FILE

class IssueManager:
    def __init__(self):
        self.issued_books = load_data(ISSUE_FILE)

    def issue(self, book, student, days):
        self.issued_books[book] = {
            "student": student,
            "issue_date": datetime.now().strftime("%Y-%m-%d"),
            "days": days
        }
        save_data(ISSUE_FILE, self.issued_books)

    def return_book(self, book):
        record = self.issued_books.pop(book, None)
        save_data(ISSUE_FILE, self.issued_books)
        return record