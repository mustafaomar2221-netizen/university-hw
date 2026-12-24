"""SQLite storage and business rules for the Library Management System."""

from datetime import date, timedelta
from pathlib import Path
import sqlite3


class LibraryDatabase:
    def __init__(self, db_path=None):
        self.db_path = Path(db_path) if db_path else Path(__file__).with_name("library.db")
        self.connection = sqlite3.connect(self.db_path)
        self.connection.row_factory = sqlite3.Row
        self.connection.execute("PRAGMA foreign_keys = ON")
        self._create_tables()

    def _create_tables(self):
        with self.connection:
            self.connection.executescript("""
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    isbn TEXT UNIQUE,
                    category TEXT,
                    publication_year INTEGER,
                    total_copies INTEGER NOT NULL CHECK(total_copies > 0),
                    available_copies INTEGER NOT NULL CHECK(available_copies >= 0 AND available_copies <= total_copies),
                    created_at TEXT NOT NULL DEFAULT (date('now'))
                );
                CREATE TABLE IF NOT EXISTS members (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    full_name TEXT NOT NULL,
                    email TEXT UNIQUE,
                    phone TEXT,
                    joined_at TEXT NOT NULL DEFAULT (date('now'))
                );
                CREATE TABLE IF NOT EXISTS loans (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    book_id INTEGER NOT NULL REFERENCES books(id) ON DELETE RESTRICT,
                    member_id INTEGER NOT NULL REFERENCES members(id) ON DELETE RESTRICT,
                    loan_date TEXT NOT NULL,
                    due_date TEXT NOT NULL,
                    return_date TEXT,
                    CHECK(due_date >= loan_date)
                );
                CREATE INDEX IF NOT EXISTS idx_loans_active ON loans(return_date, due_date);
                CREATE INDEX IF NOT EXISTS idx_books_title ON books(title);
                CREATE INDEX IF NOT EXISTS idx_members_name ON members(full_name);
            """)

    @staticmethod
    def _clean_optional(value):
        return value.strip() or None if isinstance(value, str) else value

    def add_book(self, data):
        try:
            copies = int(data["total_copies"])
            year = int(data["publication_year"]) if data.get("publication_year") else None
        except ValueError:
            raise ValueError("Copies and publication year must be whole numbers.")
        if copies < 1:
            raise ValueError("A book must have at least one copy.")
        with self.connection:
            self.connection.execute("INSERT INTO books(title,author,isbn,category,publication_year,total_copies,available_copies) VALUES(?,?,?,?,?,?,?)", (data["title"], data["author"], self._clean_optional(data.get("isbn")), self._clean_optional(data.get("category")), year, copies, copies))

    def update_book(self, book_id, data):
        try:
            copies = int(data["total_copies"])
            year = int(data["publication_year"]) if data.get("publication_year") else None
        except ValueError:
            raise ValueError("Copies and publication year must be whole numbers.")
        current = self.get_book(book_id)
        borrowed = current["total_copies"] - current["available_copies"]
        if copies < 1 or copies < borrowed:
            raise ValueError(f"Total copies cannot be less than the {borrowed} currently borrowed copy/copies.")
        with self.connection:
            self.connection.execute("UPDATE books SET title=?,author=?,isbn=?,category=?,publication_year=?,total_copies=?,available_copies=? WHERE id=?", (data["title"], data["author"], self._clean_optional(data.get("isbn")), self._clean_optional(data.get("category")), year, copies, copies-borrowed, book_id))

    def delete_book(self, book_id):
        with self.connection:
            self.connection.execute("DELETE FROM books WHERE id=?", (book_id,))

    def get_book(self, book_id):
        row = self.connection.execute("SELECT * FROM books WHERE id=?", (book_id,)).fetchone()
        if not row: raise ValueError("Book not found.")
        return row

    def search_books(self, query):
        q = f"%{query.strip()}%"
        return self.connection.execute("SELECT * FROM books WHERE title LIKE ? OR author LIKE ? OR isbn LIKE ? OR category LIKE ? ORDER BY title", (q,q,q,q)).fetchall()

    def add_member(self, data):
        with self.connection:
            self.connection.execute("INSERT INTO members(full_name,email,phone) VALUES(?,?,?)", (data["full_name"], self._clean_optional(data.get("email")), self._clean_optional(data.get("phone"))))

    def update_member(self, member_id, data):
        with self.connection:
            self.connection.execute("UPDATE members SET full_name=?,email=?,phone=? WHERE id=?", (data["full_name"], self._clean_optional(data.get("email")), self._clean_optional(data.get("phone")), member_id))

    def delete_member(self, member_id):
        with self.connection:
            self.connection.execute("DELETE FROM members WHERE id=?", (member_id,))

    def get_member(self, member_id):
        row = self.connection.execute("SELECT * FROM members WHERE id=?", (member_id,)).fetchone()
        if not row: raise ValueError("Member not found.")
        return row

    def search_members(self, query):
        q = f"%{query.strip()}%"
        return self.connection.execute("SELECT * FROM members WHERE full_name LIKE ? OR email LIKE ? OR phone LIKE ? ORDER BY full_name", (q,q,q)).fetchall()

    def available_books(self):
        return self.connection.execute("SELECT id,title,available_copies FROM books WHERE available_copies>0 ORDER BY title").fetchall()

    def issue_book(self, book_id, member_id, days):
        if days < 1 or days > 365: raise ValueError("Loan period must be between 1 and 365 days.")
        with self.connection:
            cur = self.connection.execute("UPDATE books SET available_copies=available_copies-1 WHERE id=? AND available_copies>0", (book_id,))
            if cur.rowcount != 1: raise ValueError("That book has no available copies.")
            today = date.today()
            self.connection.execute("INSERT INTO loans(book_id,member_id,loan_date,due_date) VALUES(?,?,?,?)", (book_id, member_id, today.isoformat(), (today+timedelta(days=days)).isoformat()))

    def return_book(self, loan_id):
        with self.connection:
            row = self.connection.execute("SELECT book_id,return_date FROM loans WHERE id=?", (loan_id,)).fetchone()
            if not row: raise ValueError("Loan not found.")
            if row["return_date"]: raise ValueError("This loan has already been returned.")
            self.connection.execute("UPDATE loans SET return_date=? WHERE id=?", (date.today().isoformat(), loan_id))
            self.connection.execute("UPDATE books SET available_copies=available_copies+1 WHERE id=?", (row["book_id"],))

    def get_loan(self, loan_id):
        row = self.connection.execute("SELECT l.*,b.title AS book_title,m.full_name AS member_name FROM loans l JOIN books b ON b.id=l.book_id JOIN members m ON m.id=l.member_id WHERE l.id=?", (loan_id,)).fetchone()
        if not row: raise ValueError("Loan not found.")
        return row

    def search_loans(self, query):
        q = f"%{query.strip()}%"
        return self.connection.execute("""SELECT l.*,b.title AS book_title,m.full_name AS member_name,
            CASE WHEN l.return_date IS NOT NULL THEN 'Returned' WHEN l.due_date < date('now') THEN 'Overdue' ELSE 'Active' END AS status
            FROM loans l JOIN books b ON b.id=l.book_id JOIN members m ON m.id=l.member_id
            WHERE CAST(l.id AS TEXT) LIKE ? OR b.title LIKE ? OR m.full_name LIKE ? ORDER BY l.return_date IS NULL DESC,l.due_date""", (q,q,q)).fetchall()

    def dashboard(self):
        row = self.connection.execute("""SELECT (SELECT COUNT(*) FROM books) AS books,
            (SELECT COALESCE(SUM(available_copies),0) FROM books) AS available,
            (SELECT COUNT(*) FROM members) AS members,
            (SELECT COUNT(*) FROM loans WHERE return_date IS NULL) AS loans,
            (SELECT COUNT(*) FROM loans WHERE return_date IS NULL AND due_date < date('now')) AS overdue""").fetchone()
        return dict(row)

    def close(self):
        self.connection.close()
