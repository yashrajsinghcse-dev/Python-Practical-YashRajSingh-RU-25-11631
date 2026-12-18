# ============================================================
# Name: Yash Raj Singh
# Roll Number: RU-25-11631
# Course: B.Tech Computer Science Engineering
# Unit: Unit 3
# Question: Q3.3
# Program: OOP Library Management Capstone
# ============================================================
"""Console-based Library Management System using interacting OOP classes.

Policy Configuration:
    Default Loan Period : 14 days (configurable via Library.set_default_loan_days)
    Late Fine Rate      : INR 5.00 per overdue day
    Borrowing Limit     : 3 active books per member
"""

from datetime import datetime, timedelta
from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parent


class Book:
    """Represents a book inside the library catalog."""

    def __init__(self, isbn: str, title: str, author: str, available: bool = True) -> None:
        cleaned_isbn = isbn.strip()
        if not self.validate_isbn(cleaned_isbn):
            raise ValueError(
                f"Invalid ISBN '{isbn}'. Must be a valid 10-digit or 13-digit ISBN."
            )
        if not title or not title.strip():
            raise ValueError("Book title cannot be empty.")
        if not author or not author.strip():
            raise ValueError("Book author cannot be empty.")

        self.isbn = re.sub(r"[\s-]", "", cleaned_isbn)
        self.title = title.strip()
        self.author = author.strip()
        self.available = available

    @staticmethod
    def validate_isbn(isbn: str) -> bool:
        """Validate ISBN-10 or ISBN-13 format (digits, optional final 'X' for ISBN-10)."""
        normalized = re.sub(r"[\s-]", "", isbn.strip()).upper()
        if len(normalized) == 13 and normalized.isdigit():
            return True
        if len(normalized) == 10 and normalized[:9].isdigit() and (
            normalized[9].isdigit() or normalized[9] == "X"
        ):
            return True
        return False

    def __str__(self) -> str:
        status = "Available" if self.available else "Issued"
        return f"[{self.isbn}] '{self.title}' by {self.author} ({status})"


class Member:
    """Represents a registered library member."""

    MAX_BORROW_LIMIT = 3

    def __init__(self, member_id: str, name: str) -> None:
        if not member_id or not member_id.strip():
            raise ValueError("Member ID cannot be empty.")
        if not name or not name.strip():
            raise ValueError("Member name cannot be empty.")

        self.member_id = member_id.strip().upper()
        self.name = name.strip()
        # Active loans mapped as: isbn -> issue_date (datetime)
        self.borrowed_books: dict[str, datetime] = {}
        self.borrowing_history: list[dict] = []
        self.fine_balance: float = 0.0

    def can_borrow(self) -> bool:
        """Return True if member has remaining borrowing capacity."""
        return len(self.borrowed_books) < self.MAX_BORROW_LIMIT

    def __str__(self) -> str:
        return (
            f"[{self.member_id}] {self.name} | Active Loans: {len(self.borrowed_books)}/"
            f"{self.MAX_BORROW_LIMIT} | Fine Balance: INR {self.fine_balance:.2f}"
        )


class Library:
    """Manages catalog, members, lending workflows, fines, and transaction logs."""

    DEFAULT_LOAN_DAYS = 14
    FINE_PER_DAY = 5.0

    def __init__(self, name: str = "RISU Central Library") -> None:
        self.name = name
        self.catalog: dict[str, Book] = {}
        self.members: dict[str, Member] = {}
        self.transactions: list[dict] = []

    @classmethod
    def get_default_loan_days(cls) -> int:
        """Return the current default loan period in days."""
        return cls.DEFAULT_LOAN_DAYS

    @classmethod
    def set_default_loan_days(cls, days: int) -> None:
        """Update the default loan period across the library system."""
        if days <= 0:
            raise ValueError("Default loan days must be a positive integer.")
        cls.DEFAULT_LOAN_DAYS = days

    def _log_transaction(self, action: str, detail: str) -> None:
        self.transactions.append(
            {
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "action": action,
                "detail": detail,
            }
        )

    def add_book(self, book: Book) -> None:
        if book.isbn in self.catalog:
            raise ValueError(f"Book with ISBN {book.isbn} already exists in catalog.")
        self.catalog[book.isbn] = book
        self._log_transaction("ADD_BOOK", f"Added '{book.title}' ({book.isbn})")

    def register_member(self, member: Member) -> None:
        if member.member_id in self.members:
            raise ValueError(f"Member ID '{member.member_id}' is already registered.")
        self.members[member.member_id] = member
        self._log_transaction("REGISTER_MEMBER", f"Registered {member.name} ({member.member_id})")

    def issue_book(self, member_id: str, isbn: str, issue_date: datetime | None = None) -> tuple[datetime, datetime]:
        """Issue a book to a member and return (issue_date, due_date)."""
        mid = member_id.strip().upper()
        norm_isbn = re.sub(r"[\s-]", "", isbn.strip()).upper()

        if mid not in self.members:
            raise KeyError(f"Member ID '{mid}' not found.")
        if norm_isbn not in self.catalog:
            raise KeyError(f"Book ISBN '{norm_isbn}' not found in catalog.")

        member = self.members[mid]
        book = self.catalog[norm_isbn]

        if norm_isbn in member.borrowed_books:
            raise ValueError(f"Member '{member.name}' has already borrowed '{book.title}'.")
        if not book.available:
            raise ValueError(f"Book '{book.title}' is currently unavailable (already issued).")
        if not member.can_borrow():
            raise ValueError(
                f"Borrowing limit reached ({Member.MAX_BORROW_LIMIT} books) for {member.name}."
            )

        actual_issue_date = issue_date or datetime.now()
        due_date = actual_issue_date + timedelta(days=self.get_default_loan_days())

        book.available = False
        member.borrowed_books[norm_isbn] = actual_issue_date
        member.borrowing_history.append(
            {
                "isbn": norm_isbn,
                "title": book.title,
                "issued_on": actual_issue_date.strftime("%Y-%m-%d"),
                "due_on": due_date.strftime("%Y-%m-%d"),
                "returned_on": None,
                "fine": 0.0,
            }
        )
        self._log_transaction(
            "ISSUE",
            f"Issued '{book.title}' ({norm_isbn}) to {member.name} ({mid}); due {due_date.strftime('%Y-%m-%d')}",
        )
        return actual_issue_date, due_date

    def return_book(self, member_id: str, isbn: str, return_date: datetime | None = None) -> float:
        """Return a borrowed book and return any late fine incurred."""
        mid = member_id.strip().upper()
        norm_isbn = re.sub(r"[\s-]", "", isbn.strip()).upper()

        if mid not in self.members:
            raise KeyError(f"Member ID '{mid}' not found.")
        if norm_isbn not in self.catalog:
            raise KeyError(f"Book ISBN '{norm_isbn}' not found in catalog.")

        member = self.members[mid]
        book = self.catalog[norm_isbn]

        if norm_isbn not in member.borrowed_books:
            raise ValueError(f"Member '{member.name}' does not currently hold '{book.title}'.")

        issued_on = member.borrowed_books.pop(norm_isbn)
        actual_return = return_date or datetime.now()
        days_held = max((actual_return - issued_on).days, 0)
        overdue_days = max(days_held - self.get_default_loan_days(), 0)
        fine = round(overdue_days * self.FINE_PER_DAY, 2)

        book.available = True
        member.fine_balance = round(member.fine_balance + fine, 2)

        for record in reversed(member.borrowing_history):
            if record["isbn"] == norm_isbn and record["returned_on"] is None:
                record["returned_on"] = actual_return.strftime("%Y-%m-%d")
                record["fine"] = fine
                break

        self._log_transaction(
            "RETURN",
            f"Returned '{book.title}' ({norm_isbn}) from {member.name} ({mid}) | "
            f"Days held: {days_held} | Fine: INR {fine:.2f}",
        )
        return fine

    def search_by_title(self, query: str) -> list[Book]:
        q = query.strip().lower()
        return [book for book in self.catalog.values() if q in book.title.lower()]

    def search_by_author(self, query: str) -> list[Book]:
        q = query.strip().lower()
        return [book for book in self.catalog.values() if q in book.author.lower()]

    def list_available_books(self) -> list[Book]:
        return [book for book in self.catalog.values() if book.available]


def seed_library(lib: Library) -> None:
    """Populate the library with sample books and members."""
    sample_books = [
        Book("978-0132350884", "Clean Code", "Robert C. Martin"),
        Book("978-0596517748", "JavaScript: The Good Parts", "Douglas Crockford"),
        Book("978-1491957660", "Python for Data Analysis", "Wes McKinney"),
        Book("978-0262033848", "Introduction to Algorithms", "Thomas H. Cormen"),
        Book("0134685997", "Effective Java", "Joshua Bloch"),
    ]
    for book in sample_books:
        lib.add_book(book)

    lib.register_member(Member("M001", "Yash Raj Singh"))
    lib.register_member(Member("M002", "Aarav Sharma"))


def print_menu() -> None:
    print("\n" + "-" * 58)
    print(
        f"LIBRARY MENU (Loan Period: {Library.get_default_loan_days()} days | "
        f"Fine: INR {Library.FINE_PER_DAY:.0f}/day)"
    )
    print("-" * 58)
    print(" 1. Add Book to Catalog")
    print(" 2. Register New Member")
    print(" 3. Issue Book")
    print(" 4. Return Book")
    print(" 5. Search Books by Title")
    print(" 6. Search Books by Author")
    print(" 7. List Available Books")
    print(" 8. View Member Borrowing History")
    print(" 9. View Transaction History")
    print("10. Exit")


def main() -> None:
    """Run the interactive OOP Library Management System."""
    print("=" * 62)
    print("UNIT 3 - Q3.3: OOP LIBRARY MANAGEMENT CAPSTONE")
    print("Student: Yash Raj Singh | Roll No: RU-25-11631")
    print("=" * 62)

    library = Library()
    seed_library(library)
    print(
        f"Initialized '{library.name}' with {len(library.catalog)} books "
        f"and {len(library.members)} members."
    )

    while True:
        print_menu()
        try:
            choice = input("Select an option (1-10): ").strip()
        except EOFError:
            print("\nExiting library system (EOF reached).")
            break

        try:
            if choice == "1":
                isbn = input("Enter ISBN (10 or 13 digits): ").strip()
                title = input("Enter Book Title: ").strip()
                author = input("Enter Author Name: ").strip()
                library.add_book(Book(isbn, title, author))
                print(f"Book '{title}' added successfully.")

            elif choice == "2":
                mid = input("Enter Member ID: ").strip()
                name = input("Enter Member Name: ").strip()
                library.register_member(Member(mid, name))
                print(f"Member '{name}' registered successfully.")

            elif choice == "3":
                mid = input("Enter Member ID: ").strip()
                isbn = input("Enter Book ISBN: ").strip()
                issue_dt, due_dt = library.issue_book(mid, isbn)
                print(
                    f"Book issued on {issue_dt.strftime('%Y-%m-%d')}. "
                    f"Due date: {due_dt.strftime('%Y-%m-%d')}."
                )

            elif choice == "4":
                mid = input("Enter Member ID: ").strip()
                isbn = input("Enter Book ISBN: ").strip()
                days_raw = input("Simulate days held (blank for today): ").strip()
                ret_dt = None
                if days_raw:
                    norm_isbn = re.sub(r"[\s-]", "", isbn.strip()).upper()
                    mem = library.members.get(mid.strip().upper())
                    if mem and norm_isbn in mem.borrowed_books:
                        ret_dt = mem.borrowed_books[norm_isbn] + timedelta(days=int(days_raw))
                fine = library.return_book(mid, isbn, return_date=ret_dt)
                print(f"Book returned successfully. Late Fine: INR {fine:.2f}")

            elif choice == "5":
                query = input("Enter title keyword: ").strip()
                matches = library.search_by_title(query)
                if not matches:
                    print("No books matched that title.")
                else:
                    for book in matches:
                        print(f"  - {book}")

            elif choice == "6":
                query = input("Enter author keyword: ").strip()
                matches = library.search_by_author(query)
                if not matches:
                    print("No books matched that author.")
                else:
                    for book in matches:
                        print(f"  - {book}")

            elif choice == "7":
                available = library.list_available_books()
                if not available:
                    print("No books are currently available.")
                else:
                    print(f"\nAvailable Books ({len(available)}):")
                    for book in available:
                        print(f"  - {book}")

            elif choice == "8":
                mid = input("Enter Member ID: ").strip().upper()
                if mid not in library.members:
                    print(f"[Error] Member '{mid}' not found.")
                    continue
                member = library.members[mid]
                print(f"\n{member}")
                if not member.borrowing_history:
                    print("  No borrowing records yet.")
                else:
                    for rec in member.borrowing_history:
                        ret_text = rec["returned_on"] or "Not Returned"
                        print(
                            f"  - {rec['title']} ({rec['isbn']}) | Issued: {rec['issued_on']} | "
                            f"Due: {rec['due_on']} | Returned: {ret_text} | Fine: INR {rec['fine']:.2f}"
                        )

            elif choice == "9":
                print(f"\nTransaction Log ({len(library.transactions)} entries):")
                for tx in library.transactions:
                    print(f"  [{tx['timestamp']}] {tx['action']:<16} | {tx['detail']}")

            elif choice == "10":
                print("Thank you for using the Library Management System.")
                break

            else:
                print("[Error] Invalid option. Choose a number between 1 and 10.")

        except (ValueError, KeyError) as exc:
            print(f"[Error] {exc}")


if __name__ == "__main__":
    main()
