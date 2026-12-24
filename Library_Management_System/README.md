# Library Management System

A desktop database project written in Python. It uses **SQLite 3** for storage and **Tkinter** for the user interface. Both are included with most Python installations, so no third-party packages are needed.

## Features

- Add, edit, delete, search, and list books
- Track ISBN, author, category, publication year, total copies, and available copies
- Register and manage library members
- Issue a book to a member with a configurable loan period
- Record returns and automatically update available stock
- See active and returned loans, due dates, and overdue loans
- Dashboard counts for titles, available copies, members, active loans, and overdue loans
- SQLite foreign keys and checks protect relationships and copy counts

## Run in PyCharm

1. Extract `Library_Management_System.zip`.
2. In PyCharm, choose **Open** and select the extracted `Library_Management_System` folder.
3. Make sure the project uses Python 3.9 or newer.
4. Open `main.py` and click **Run**.

The application creates `library.db` in the project folder the first time it runs. This file stores the records you enter. It is excluded from Git so the database can be created locally for each user.

## Suggested demo

1. Add a book and a member.
2. Open **Loans & Returns**, choose **Issue Book**, and select both records.
3. Confirm that available copies decrease and the active-loan count increases.
4. Select the loan and choose **Return Selected**. Available copies increase again.
5. Search by book title, author, ISBN, member name, or loan ID.

## Project files

| File | Purpose |
| --- | --- |
| `main.py` | Tkinter desktop interface and user actions |
| `database.py` | SQLite schema, queries, and circulation rules |
| `library.db` | Created automatically when the app starts; contains local data |
| `.gitignore` | Keeps Python cache and local database files out of Git |

## Database design

- `books`: one row per book title and its copy counts
- `members`: registered borrowers
- `loans`: book/member relationship, issue date, due date, and return date

Each loan references one book and one member. Returning a loan is recorded in its existing row so the library keeps its borrowing history.

## GitHub

Extract the ZIP, review the files, then create a GitHub repository and push the extracted project folder. Do not commit the generated `library.db` file if you want every person who runs the project to start with a fresh database.
