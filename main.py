from books import Library
from issue import IssueManager
from fine import calculate_fine
from menu import display_menu

def run_library():
    lib = Library()
    issue_manager = IssueManager()

    while True:
        display_menu()
        choice = input("Enter your choice: ")

        # 1. Display Books
        if choice == "1":
            lib.display_books()

        # 2. Issue Book
        elif choice == "2":
            book = input("Enter book name: ").lower()

            if not lib.is_available(book):
                print("Book not available!")
                continue

            student = input("Enter student name: ")
            days = int(input("Enter number of days: "))

            lib.issue_book(book)
            issue_manager.issue(book, student, days)

            print("\nBook issued successfully!")
            print(f"Book: {book}")
            print(f"Issued to: {student}")
            print(f"For {days} days")

        # 3. Return Book
        elif choice == "3":
            book = input("Enter book name: ").lower()

            record = issue_manager.return_book(book)

            if not record:
                print("No record found!")
                continue

            lib.return_book(book)

            total_days, fine = calculate_fine(record["issue_date"], record["days"])

            print("\n===== RETURN DETAILS =====")
            print(f"Student Name : {record['student']}")
            print(f"Book Name    : {book}")
            print(f"Allowed Days : {record['days']}")
            print(f"Days Taken   : {total_days}")

            if total_days > record["days"]:
                print(f"Late by      : {total_days - record['days']} days")

            if fine > 0:
                print(f"Fine         : ₹{fine}")
            else:
                print("Returned on time. No fine.")

        # 4. Exit
        elif choice == "4":
            print("Exiting Library System...")
            break

        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    run_library()