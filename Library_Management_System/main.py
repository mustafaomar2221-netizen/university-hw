"""Library Management System — a small Tkinter + SQLite desktop application."""

from datetime import date
import tkinter as tk
from tkinter import messagebox, ttk

from database import LibraryDatabase


class LibraryApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Library Management System")
        self.geometry("1120x720")
        self.minsize(900, 580)
        self.db = LibraryDatabase()
        self.configure(bg="#f3f6fb")
        self._style()
        self._build()
        self.refresh_all()
        self.protocol("WM_DELETE_WINDOW", self.on_close)

    def _style(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TFrame", background="#f3f6fb")
        style.configure("TLabel", background="#f3f6fb", foreground="#243247", font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Segoe UI", 22, "bold"), foreground="#14243a")
        style.configure("Subtitle.TLabel", font=("Segoe UI", 10), foreground="#64748b")
        style.configure("TButton", font=("Segoe UI", 9), padding=(10, 7))
        style.configure("Accent.TButton", background="#2563eb", foreground="white")
        style.map("Accent.TButton", background=[("active", "#1d4ed8")])
        style.configure("Treeview", rowheight=30, font=("Segoe UI", 9), background="white", fieldbackground="white")
        style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"), background="#e8eef7", foreground="#243247", padding=7)
        style.configure("TNotebook", background="#f3f6fb", borderwidth=0)
        style.configure("TNotebook.Tab", padding=(16, 9), font=("Segoe UI", 10, "bold"))

    def _build(self):
        header = ttk.Frame(self, padding=(24, 20, 24, 12))
        header.pack(fill="x")
        ttk.Label(header, text="Library Management System", style="Title.TLabel").pack(anchor="w")
        ttk.Label(header, text="Manage your collection, members, and book circulation", style="Subtitle.TLabel").pack(anchor="w", pady=(4, 0))

        self.stats = ttk.Frame(self, padding=(24, 4, 24, 15))
        self.stats.pack(fill="x")
        self.stat_labels = {}
        for key, label in (("books", "BOOK TITLES"), ("available", "AVAILABLE COPIES"), ("members", "MEMBERS"), ("loans", "ACTIVE LOANS"), ("overdue", "OVERDUE")):
            card = tk.Frame(self.stats, bg="white", highlightbackground="#dbe4f0", highlightthickness=1, padx=15, pady=11)
            card.pack(side="left", fill="x", expand=True, padx=(0, 10))
            tk.Label(card, text=label, bg="white", fg="#64748b", font=("Segoe UI", 8, "bold")).pack(anchor="w")
            value = tk.Label(card, text="0", bg="white", fg="#14243a", font=("Segoe UI", 21, "bold"))
            value.pack(anchor="w", pady=(3, 0))
            self.stat_labels[key] = value

        body = ttk.Frame(self, padding=(24, 0, 24, 20))
        body.pack(fill="both", expand=True)
        self.tabs = ttk.Notebook(body)
        self.tabs.pack(fill="both", expand=True)
        self.book_tab = ttk.Frame(self.tabs, padding=12)
        self.member_tab = ttk.Frame(self.tabs, padding=12)
        self.loan_tab = ttk.Frame(self.tabs, padding=12)
        self.tabs.add(self.book_tab, text="Books")
        self.tabs.add(self.member_tab, text="Members")
        self.tabs.add(self.loan_tab, text="Loans & Returns")
        self._build_books()
        self._build_members()
        self._build_loans()

    def _toolbar(self, parent, search_callback, buttons):
        bar = ttk.Frame(parent)
        bar.pack(fill="x", pady=(0, 10))
        search = ttk.Entry(bar, width=32)
        search.pack(side="left", padx=(0, 8), ipady=4)
        search.insert(0, "Search...")
        search.bind("<FocusIn>", lambda _e: search.delete(0, "end") if search.get() == "Search..." else None)
        search.bind("<KeyRelease>", lambda _e: search_callback(search.get()))
        for text, callback, accent in buttons:
            ttk.Button(bar, text=text, command=callback, style="Accent.TButton" if accent else "TButton").pack(side="right", padx=(6, 0))
        return search

    def _tree(self, parent, columns, headings, widths):
        wrap = ttk.Frame(parent)
        wrap.pack(fill="both", expand=True)
        tree = ttk.Treeview(wrap, columns=columns, show="headings", selectmode="browse")
        for col, heading, width in zip(columns, headings, widths):
            tree.heading(col, text=heading)
            tree.column(col, width=width, minwidth=70, anchor="w")
        ybar = ttk.Scrollbar(wrap, orient="vertical", command=tree.yview)
        xbar = ttk.Scrollbar(wrap, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=ybar.set, xscrollcommand=xbar.set)
        tree.grid(row=0, column=0, sticky="nsew")
        ybar.grid(row=0, column=1, sticky="ns")
        xbar.grid(row=1, column=0, sticky="ew")
        wrap.rowconfigure(0, weight=1)
        wrap.columnconfigure(0, weight=1)
        tree.tag_configure("overdue", foreground="#b91c1c")
        return tree

    def _build_books(self):
        self.book_search = self._toolbar(self.book_tab, self.load_books, [("Delete", self.delete_book, False), ("Edit", self.edit_book, False), ("+ Add Book", self.add_book, True)])
        self.books = self._tree(self.book_tab, ("id", "title", "author", "isbn", "category", "year", "copies", "available"), ("ID", "Title", "Author", "ISBN", "Category", "Year", "Copies", "Available"), (55, 220, 160, 135, 120, 70, 70, 80))

    def _build_members(self):
        self.member_search = self._toolbar(self.member_tab, self.load_members, [("Delete", self.delete_member, False), ("Edit", self.edit_member, False), ("+ Add Member", self.add_member, True)])
        self.members = self._tree(self.member_tab, ("id", "name", "email", "phone", "joined"), ("ID", "Full Name", "Email", "Phone", "Date Joined"), (60, 240, 260, 170, 130))

    def _build_loans(self):
        self.loan_search = self._toolbar(self.loan_tab, self.load_loans, [("Return Selected", self.return_loan, False), ("+ Issue Book", self.issue_book, True)])
        self.loans = self._tree(self.loan_tab, ("id", "book", "member", "loan_date", "due_date", "return_date", "status"), ("Loan ID", "Book", "Member", "Borrowed", "Due", "Returned", "Status"), (70, 245, 200, 110, 110, 110, 100))

    def _refresh_stats(self):
        d = self.db.dashboard()
        for key, value in d.items():
            self.stat_labels[key].configure(text=str(value))

    @staticmethod
    def _replace(tree, rows, formatter, overdue_ids=()):
        tree.delete(*tree.get_children())
        for row in rows:
            tags = ("overdue",) if row[0] in overdue_ids else ()
            tree.insert("", "end", values=formatter(row), tags=tags)

    def load_books(self, query=""):
        rows = self.db.search_books(query)
        self._replace(self.books, rows, lambda r: (r["id"], r["title"], r["author"], r["isbn"] or "", r["category"] or "", r["publication_year"] or "", r["total_copies"], r["available_copies"]))

    def load_members(self, query=""):
        rows = self.db.search_members(query)
        self._replace(self.members, rows, lambda r: (r["id"], r["full_name"], r["email"] or "", r["phone"] or "", r["joined_at"]))

    def load_loans(self, query=""):
        rows = self.db.search_loans(query)
        overdue = [r["id"] for r in rows if r["status"] == "Overdue"]
        self._replace(self.loans, rows, lambda r: (r["id"], r["book_title"], r["member_name"], r["loan_date"], r["due_date"], r["return_date"] or "—", r["status"]), overdue)

    def refresh_all(self):
        self.load_books(self.book_search.get() if hasattr(self, "book_search") else "")
        self.load_members(self.member_search.get() if hasattr(self, "member_search") else "")
        self.load_loans(self.loan_search.get() if hasattr(self, "loan_search") else "")
        self._refresh_stats()

    def _selected_id(self, tree, label):
        selection = tree.selection()
        if not selection:
            messagebox.showinfo("Select a record", f"Please select a {label} first.")
            return None
        return int(tree.item(selection[0], "values")[0])

    def _form(self, title, fields, initial=None):
        initial = initial or {}
        win = tk.Toplevel(self)
        win.title(title)
        win.transient(self)
        win.grab_set()
        win.resizable(False, False)
        outer = ttk.Frame(win, padding=18)
        outer.pack(fill="both", expand=True)
        entries = {}
        for i, (key, label, required) in enumerate(fields):
            ttk.Label(outer, text=label + (" *" if required else "")).grid(row=i, column=0, sticky="w", padx=(0, 15), pady=6)
            entry = ttk.Entry(outer, width=38)
            entry.grid(row=i, column=1, sticky="ew", pady=6, ipady=3)
            if initial.get(key) is not None:
                entry.insert(0, str(initial[key]))
            entries[key] = entry
        result = {"value": None}
        def save():
            values = {key: entry.get().strip() for key, entry in entries.items()}
            missing = [label for key, label, required in fields if required and not values[key]]
            if missing:
                messagebox.showerror("Required information", "Please fill in: " + ", ".join(missing), parent=win)
                return
            result["value"] = values
            win.destroy()
        actions = ttk.Frame(outer)
        actions.grid(row=len(fields), column=0, columnspan=2, sticky="e", pady=(12, 0))
        ttk.Button(actions, text="Cancel", command=win.destroy).pack(side="right", padx=(8, 0))
        ttk.Button(actions, text="Save", command=save, style="Accent.TButton").pack(side="right")
        win.bind("<Return>", lambda _e: save())
        win.bind("<Escape>", lambda _e: win.destroy())
        win.update_idletasks()
        win.geometry(f"+{self.winfo_rootx()+100}+{self.winfo_rooty()+80}")
        self.wait_window(win)
        return result["value"]

    def add_book(self):
        values = self._form("Add Book", [("title", "Title", True), ("author", "Author", True), ("isbn", "ISBN", False), ("category", "Category", False), ("publication_year", "Publication year", False), ("total_copies", "Number of copies", True)])
        if values:
            try:
                self.db.add_book(values)
                self.refresh_all()
            except (ValueError, Exception) as exc:
                messagebox.showerror("Could not save book", str(exc))

    def edit_book(self):
        book_id = self._selected_id(self.books, "book")
        if book_id is None: return
        book = self.db.get_book(book_id)
        values = self._form("Edit Book", [("title", "Title", True), ("author", "Author", True), ("isbn", "ISBN", False), ("category", "Category", False), ("publication_year", "Publication year", False), ("total_copies", "Number of copies", True)], book)
        if values:
            try:
                self.db.update_book(book_id, values)
                self.refresh_all()
            except Exception as exc:
                messagebox.showerror("Could not update book", str(exc))

    def delete_book(self):
        book_id = self._selected_id(self.books, "book")
        if book_id is not None and messagebox.askyesno("Delete book", "Delete the selected book? Books with loan history cannot be deleted."):
            try:
                self.db.delete_book(book_id)
                self.refresh_all()
            except Exception as exc:
                messagebox.showerror("Could not delete book", str(exc))

    def add_member(self):
        values = self._form("Add Member", [("full_name", "Full name", True), ("email", "Email", False), ("phone", "Phone", False)])
        if values:
            try:
                self.db.add_member(values)
                self.refresh_all()
            except Exception as exc:
                messagebox.showerror("Could not save member", str(exc))

    def edit_member(self):
        member_id = self._selected_id(self.members, "member")
        if member_id is None: return
        member = self.db.get_member(member_id)
        values = self._form("Edit Member", [("full_name", "Full name", True), ("email", "Email", False), ("phone", "Phone", False)], member)
        if values:
            try:
                self.db.update_member(member_id, values)
                self.refresh_all()
            except Exception as exc:
                messagebox.showerror("Could not update member", str(exc))

    def delete_member(self):
        member_id = self._selected_id(self.members, "member")
        if member_id is not None and messagebox.askyesno("Delete member", "Delete the selected member? Members with loan history cannot be deleted."):
            try:
                self.db.delete_member(member_id)
                self.refresh_all()
            except Exception as exc:
                messagebox.showerror("Could not delete member", str(exc))

    def issue_book(self):
        books = self.db.available_books()
        members = self.db.search_members("")
        if not books:
            messagebox.showinfo("No available books", "Add a book with available copies before issuing one.")
            return
        if not members:
            messagebox.showinfo("No members", "Register a member before issuing a book.")
            return
        win = tk.Toplevel(self)
        win.title("Issue Book")
        win.transient(self)
        win.grab_set()
        outer = ttk.Frame(win, padding=18)
        outer.pack(fill="both", expand=True)
        ttk.Label(outer, text="Book").grid(row=0, column=0, sticky="w", pady=8, padx=(0, 12))
        book_var = tk.StringVar()
        book_box = ttk.Combobox(outer, textvariable=book_var, state="readonly", width=42, values=[f'{b["id"]} — {b["title"]} ({b["available_copies"]} available)' for b in books])
        book_box.grid(row=0, column=1, pady=8)
        ttk.Label(outer, text="Member").grid(row=1, column=0, sticky="w", pady=8, padx=(0, 12))
        member_var = tk.StringVar()
        member_box = ttk.Combobox(outer, textvariable=member_var, state="readonly", width=42, values=[f'{m["id"]} — {m["full_name"]}' for m in members])
        member_box.grid(row=1, column=1, pady=8)
        ttk.Label(outer, text="Loan period (days)").grid(row=2, column=0, sticky="w", pady=8, padx=(0, 12))
        days = ttk.Entry(outer, width=10)
        days.insert(0, "14")
        days.grid(row=2, column=1, sticky="w", pady=8)
        def issue():
            if not book_var.get() or not member_var.get():
                messagebox.showerror("Missing selection", "Choose a book and a member.", parent=win)
                return
            try:
                self.db.issue_book(int(book_var.get().split(" — ")[0]), int(member_var.get().split(" — ")[0]), int(days.get()))
                win.destroy()
                self.refresh_all()
            except Exception as exc:
                messagebox.showerror("Could not issue book", str(exc), parent=win)
        actions = ttk.Frame(outer)
        actions.grid(row=3, column=0, columnspan=2, sticky="e", pady=(12, 0))
        ttk.Button(actions, text="Cancel", command=win.destroy).pack(side="right", padx=(8, 0))
        ttk.Button(actions, text="Issue Book", command=issue, style="Accent.TButton").pack(side="right")
        win.update_idletasks()
        win.geometry(f"+{self.winfo_rootx()+100}+{self.winfo_rooty()+80}")

    def return_loan(self):
        loan_id = self._selected_id(self.loans, "loan")
        if loan_id is None: return
        row = self.db.get_loan(loan_id)
        if row["return_date"]:
            messagebox.showinfo("Already returned", "This book has already been returned.")
            return
        if messagebox.askyesno("Return book", f'Mark "{row["book_title"]}" as returned today?'):
            self.db.return_book(loan_id)
            self.refresh_all()

    def on_close(self):
        self.db.close()
        self.destroy()


if __name__ == "__main__":
    LibraryApp().mainloop()
