# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 3
# Question: 3.3

from datetime import date, timedelta


class Book:
    def __init__(self, isbn, title, author):
        if not self.is_valid_isbn(isbn):
            raise ValueError("ISBN must be 13 digits with a valid check digit.")
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def is_valid_isbn(isbn):
        if len(isbn) != 13 or not isbn.isdigit():
            return False
        return sum(int(d) * (1 if i % 2 == 0 else 3) for i, d in enumerate(isbn)) % 10 == 0

    def __str__(self):
        status = "Available" if self.available else "Issued"
        return f"{self.isbn} | {self.title} - {self.author} [{status}]"


class Member:
    LIMIT = 2

    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = {}  # isbn -> due date
        self.fine = 0.0


class Library:
    loan_days = 14
    FINE_PER_DAY = 5

    def __init__(self):
        self.books, self.members, self.log = {}, {}, []

    @classmethod
    def set_loan_days(cls, days):
        if days <= 0:
            raise ValueError("Loan days must be positive.")
        cls.loan_days = days

    def add_book(self, book):
        self.books[book.isbn] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def _lookup(self, member_id, isbn):
        if member_id not in self.members:
            raise ValueError("Member not found.")
        if isbn not in self.books:
            raise ValueError("Book not found.")
        return self.members[member_id], self.books[isbn]

    def issue(self, member_id, isbn):
        member, book = self._lookup(member_id, isbn)
        if not book.available:
            raise ValueError("Book is already issued.")
        if len(member.borrowed) >= Member.LIMIT:
            raise ValueError(f"Borrowing limit of {Member.LIMIT} reached.")
        due = date.today() + timedelta(days=self.loan_days)
        member.borrowed[isbn] = due
        book.available = False
        self.log.append(f"{date.today()} ISSUE {isbn} to {member_id}, due {due}")
        return due

    def return_book(self, member_id, isbn, days_late=None):
        member, book = self._lookup(member_id, isbn)
        if isbn not in member.borrowed:
            raise ValueError("This member has not borrowed that book.")
        if days_late is None:
            days_late = (date.today() - member.borrowed[isbn]).days
        fine = max(days_late, 0) * self.FINE_PER_DAY
        member.fine += fine
        del member.borrowed[isbn]
        book.available = True
        self.log.append(f"{date.today()} RETURN {isbn} by {member_id}, fine {fine}")
        return fine

    def search(self, text):
        text = text.lower()
        return [b for b in self.books.values()
                if text in b.title.lower() or text in b.author.lower()]


library = Library()
for isbn, title, author in [
    ("9780132350884", "Clean Code", "Robert Martin"),
    ("9780262033848", "Introduction to Algorithms", "Cormen"),
    ("9781491946008", "Fluent Python", "Luciano Ramalho"),
]:
    library.add_book(Book(isbn, title, author))
library.add_member(Member("M1", "Asha"))
library.add_member(Member("M2", "Ravi"))

while True:
    print("\n1.Catalog 2.Search 3.Issue 4.Return 5.Members 6.Log")
    print("7.Add book 8.Add member 9.Set loan days 0.Exit")
    choice = input("Choice: ").strip()
    try:
        if choice == "1":
            print(*library.books.values(), sep="\n")
        elif choice == "2":
            found = library.search(input("Title or author: ").strip())
            print(*(found or ["No match."]), sep="\n")
        elif choice == "3":
            due = library.issue(input("Member ID: ").strip().upper(), input("ISBN: ").strip())
            print("Issued. Due on", due)
        elif choice == "4":
            member_id = input("Member ID: ").strip().upper()
            isbn = input("ISBN: ").strip()
            late = input("Days late (Enter = calculate from today): ").strip()
            fine = library.return_book(member_id, isbn, int(late) if late else None)
            print("Returned. Fine: Rs.", fine)
        elif choice == "5":
            for m in library.members.values():
                print(f"{m.member_id} {m.name} | books: {list(m.borrowed)} | fine: {m.fine}")
        elif choice == "6":
            print(*(library.log or ["No transactions yet."]), sep="\n")
        elif choice == "7":
            library.add_book(Book(input("ISBN-13: ").strip(), input("Title: "), input("Author: ")))
            print("Book added.")
        elif choice == "8":
            library.add_member(Member(input("Member ID: ").strip().upper(), input("Name: ")))
            print("Member added.")
        elif choice == "9":
            Library.set_loan_days(int(input("Loan days: ")))
            print("Updated.")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Error:", error)
