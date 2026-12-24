# Practical Lab 1 — SQLite Basics
#
#
# import sqlite3
#
# # Connect to database
# connection = sqlite3.connect("university.db")
#
# # Create cursor
# cursor = connection.cursor()
#
#
# # 1. Create students table
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS students (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     name TEXT NOT NULL,
#     email TEXT UNIQUE NOT NULL,
#     department TEXT NOT NULL,
#     semester INTEGER NOT NULL
# )
# """)
#
#
# # 2. Insert five students
# students = [
#     ("Ahmad", "ahmad@gmail.com", "Computer Science", 3),
#     ("Ali", "ali@gmail.com", "Information Systems", 2),
#     ("Sara", "sara@gmail.com", "Software Engineering", 4),
#     ("Zahra", "zahra@gmail.com", "Computer Science", 3),
#     ("Omar", "omar@gmail.com", "Cyber Security", 5)
# ]
#
# cursor.executemany("""
# INSERT OR IGNORE INTO students
# (name, email, department, semester)
# VALUES (?, ?, ?, ?)
# """, students)
#
# connection.commit()
#
#
# # 3. Display all records
# print("\nALL STUDENTS")
#
# cursor.execute("SELECT * FROM students")
#
# for student in cursor.fetchall():
#     print(student)
#
#
# # 4. Search by semester
# semester = 3
#
# print(f"\nSTUDENTS IN SEMESTER {semester}")
#
# cursor.execute("""
# SELECT * FROM students
# WHERE semester = ?
# """, (semester,))
#
# for student in cursor.fetchall():
#     print(student)
#
#
# # 5. Update department
# cursor.execute("""
# UPDATE students
# SET department = ?
# WHERE id = ?
# """, ("Artificial Intelligence", 1))
#
# connection.commit()
#
# print("\nSTUDENT UPDATED")
#
#
# # 6. Delete student by ID
# cursor.execute("""
# DELETE FROM students
# WHERE id = ?
# """, (5,))
#
# connection.commit()
#
# print("\nSTUDENT DELETED")
#
#
# # 7. Display final table
# print("\nFINAL STUDENT RECORDS")
#
# cursor.execute("SELECT * FROM students")
#
# for student in cursor.fetchall():
#     print(student)
#
#
# # Close connection
# connection.close()
#
#
# Practical Lab 2 — Transaction Exercise
#
#
# import sqlite3
#
# connection = sqlite3.connect("bank.db")
# cursor = connection.cursor()
#
# # Create accounts table
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS accounts (
#     id INTEGER PRIMARY KEY,
#     name TEXT NOT NULL,
#     balance REAL NOT NULL CHECK(balance >= 0)
# )
# """)
#
# # Insert sample accounts
# cursor.executemany("""
# INSERT OR IGNORE INTO accounts (id, name, balance)
# VALUES (?, ?, ?)
# """, [
#     (1, "Ahmad", 1000),
#     (2, "Ali", 500)
# ])
#
# connection.commit()
#
#
# # Display balances
# def show_balances():
#
#     cursor.execute("""
#     SELECT * FROM accounts
#     ORDER BY id
#     """)
#
#     for account in cursor.fetchall():
#         print(account)
#
#
# # Transfer money
# def transfer_money(sender_id, receiver_id, amount):
#
#     if amount <= 0:
#         print("Transfer amount must be positive!")
#         return
#
#     if sender_id == receiver_id:
#         print("Cannot transfer to the same account!")
#         return
#
#     try:
#
#         # Start transaction
#         connection.execute("BEGIN")
#
#         # Check sender balance
#         cursor.execute("""
#         SELECT balance FROM accounts
#         WHERE id = ?
#         """, (sender_id,))
#
#         sender = cursor.fetchone()
#
#         if sender is None:
#             raise ValueError("Sender account not found")
#
#         if sender[0] < amount:
#             raise ValueError("Insufficient balance")
#
#         # Check receiver
#         cursor.execute("""
#         SELECT id FROM accounts
#         WHERE id = ?
#         """, (receiver_id,))
#
#         if cursor.fetchone() is None:
#             raise ValueError("Receiver account not found")
#
#         # Subtract from sender
#         cursor.execute("""
#         UPDATE accounts
#         SET balance = balance - ?
#         WHERE id = ?
#         """, (amount, sender_id))
#
#         # Add to receiver
#         cursor.execute("""
#         UPDATE accounts
#         SET balance = balance + ?
#         WHERE id = ?
#         """, (amount, receiver_id))
#
#         # Save both operations
#         connection.commit()
#
#         print(f"\nSuccessfully transferred ${amount}")
#
#     except (ValueError, sqlite3.Error) as error:
#
#         # Undo all changes
#         connection.rollback()
#
#         print("Transfer failed:", error)
#         print("Transaction rolled back!")
#
#
# # Balances before
# print("BEFORE TRANSFER")
# show_balances()
#
# # Perform transfer
# transfer_money(1, 2, 200)
#
# # Balances after
# print("\nAFTER TRANSFER")
# show_balances()
#
# connection.close()
#
#
# Practical Lab 3 — Student CRUD GUI
#
#
# import tkinter as tk
# from tkinter import ttk, messagebox
# import sqlite3
#
#
# # ================= DATABASE =================
#
# connection = sqlite3.connect("students_gui.db")
#
# cursor = connection.cursor()
#
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS students (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     name TEXT NOT NULL,
#     email TEXT UNIQUE NOT NULL,
#     department TEXT NOT NULL,
#     semester INTEGER NOT NULL
# )
# """)
#
# connection.commit()
#
#
# # ================= WINDOW =================
#
# root = tk.Tk()
# root.title("Student CRUD Application")
# root.geometry("850x600")
#
#
# # Variables
# selected_id = None
#
# name_var = tk.StringVar()
# email_var = tk.StringVar()
# department_var = tk.StringVar()
# semester_var = tk.StringVar()
# search_var = tk.StringVar()
#
#
# # ================= FORM =================
#
# form_frame = ttk.LabelFrame(
#     root,
#     text="Student Information",
#     padding=15
# )
#
# form_frame.pack(fill="x", padx=15, pady=10)
#
#
# # Name
# ttk.Label(form_frame, text="Name").grid(
#     row=0, column=0, padx=5, pady=5
# )
#
# ttk.Entry(
#     form_frame,
#     textvariable=name_var
# ).grid(row=0, column=1, padx=5, pady=5)
#
#
# # Email
# ttk.Label(form_frame, text="Email").grid(
#     row=0, column=2, padx=5, pady=5
# )
#
# ttk.Entry(
#     form_frame,
#     textvariable=email_var
# ).grid(row=0, column=3, padx=5, pady=5)
#
#
# # Department
# ttk.Label(form_frame, text="Department").grid(
#     row=1, column=0, padx=5, pady=5
# )
#
# department_combo = ttk.Combobox(
#     form_frame,
#     textvariable=department_var,
#     values=[
#         "Computer Science",
#         "Information Systems",
#         "Software Engineering",
#         "Artificial Intelligence",
#         "Cyber Security"
#     ],
#     state="readonly"
# )
#
# department_combo.grid(
#     row=1, column=1, padx=5, pady=5
# )
#
#
# # Semester
# ttk.Label(form_frame, text="Semester").grid(
#     row=1, column=2, padx=5, pady=5
# )
#
# semester_combo = ttk.Combobox(
#     form_frame,
#     textvariable=semester_var,
#     values=[str(i) for i in range(1, 9)],
#     state="readonly"
# )
#
# semester_combo.grid(
#     row=1, column=3, padx=5, pady=5
# )
#
#
# # ================= DATABASE FUNCTIONS =================
#
# def get_student_data():
#
#     return (
#         name_var.get().strip(),
#         email_var.get().strip(),
#         department_var.get(),
#         semester_var.get()
#     )
#
#
# def validate_data():
#
#     name, email, department, semester = get_student_data()
#
#     if not name or not email or not department or not semester:
#
#         messagebox.showwarning(
#             "Validation",
#             "All fields are required!"
#         )
#
#         return False
#
#     if "@" not in email or "." not in email.split("@")[-1]:
#
#         messagebox.showwarning(
#             "Validation",
#             "Enter a valid email address!"
#         )
#
#         return False
#
#     return True
#
#
# # ================= DISPLAY RECORDS =================
#
# def load_students(search=""):
#
#     for item in tree.get_children():
#         tree.delete(item)
#
#     cursor.execute("""
#     SELECT * FROM students
#     WHERE name LIKE ?
#     ORDER BY id
#     """, (f"%{search}%",))
#
#     records = cursor.fetchall()
#
#     for student in records:
#         tree.insert("", tk.END, values=student)
#
#
# # ================= CREATE =================
#
# def add_student():
#
#     if not validate_data():
#         return
#
#     try:
#
#         data = get_student_data()
#
#         cursor.execute("""
#         INSERT INTO students
#         (name, email, department, semester)
#         VALUES (?, ?, ?, ?)
#         """, data)
#
#         connection.commit()
#
#         messagebox.showinfo(
#             "Success",
#             "Student added successfully!"
#         )
#
#         clear_form()
#         load_students()
#
#     except sqlite3.IntegrityError:
#
#         connection.rollback()
#
#         messagebox.showerror(
#             "Duplicate Email",
#             "This email already exists!"
#         )
#
#
# # ================= SELECT RECORD =================
#
# def select_student(event):
#
#     global selected_id
#
#     selected = tree.selection()
#
#     if not selected:
#         return
#
#     values = tree.item(selected[0], "values")
#
#     selected_id = int(values[0])
#
#     name_var.set(values[1])
#     email_var.set(values[2])
#     department_var.set(values[3])
#     semester_var.set(str(values[4]))
#
#
# # ================= UPDATE =================
#
# def update_student():
#
#     if selected_id is None:
#
#         messagebox.showwarning(
#             "Selection",
#             "Select a student first!"
#         )
#
#         return
#
#     if not validate_data():
#         return
#
#     try:
#
#         cursor.execute("""
#         UPDATE students
#         SET name = ?,
#             email = ?,
#             department = ?,
#             semester = ?
#         WHERE id = ?
#         """, (*get_student_data(), selected_id))
#
#         connection.commit()
#
#         messagebox.showinfo(
#             "Success",
#             "Student updated successfully!"
#         )
#
#         clear_form()
#         load_students()
#
#     except sqlite3.IntegrityError:
#
#         connection.rollback()
#
#         messagebox.showerror(
#             "Duplicate Email",
#             "This email already exists!"
#         )
#
#
# # ================= DELETE =================
#
# def delete_student():
#
#     if selected_id is None:
#
#         messagebox.showwarning(
#             "Selection",
#             "Select a student first!"
#         )
#
#         return
#
#     answer = messagebox.askyesno(
#         "Confirm Delete",
#         "Are you sure you want to delete this student?"
#     )
#
#     if answer:
#
#         cursor.execute("""
#         DELETE FROM students
#         WHERE id = ?
#         """, (selected_id,))
#
#         connection.commit()
#
#         messagebox.showinfo(
#             "Success",
#             "Student deleted!"
#         )
#
#         clear_form()
#         load_students()
#
#
# # ================= CLEAR =================
#
# def clear_form():
#
#     global selected_id
#
#     selected_id = None
#
#     name_var.set("")
#     email_var.set("")
#     department_var.set("")
#     semester_var.set("")
#
#     for item in tree.selection():
#         tree.selection_remove(item)
#
#
# # ================= SEARCH =================
#
# def search_students(*args):
#
#     load_students(search_var.get())
#
#
# # ================= SEARCH SECTION =================
#
# search_frame = ttk.LabelFrame(
#     root,
#     text="Search Students",
#     padding=10
# )
#
# search_frame.pack(fill="x", padx=15, pady=5)
#
# ttk.Label(
#     search_frame,
#     text="Search by name:"
# ).pack(side="left", padx=5)
#
# ttk.Entry(
#     search_frame,
#     textvariable=search_var
# ).pack(side="left", fill="x", expand=True, padx=5)
#
# search_var.trace_add(
#     "write",
#     search_students
# )
#
#
# # ================= TABLE =================
#
# table_frame = ttk.Frame(root)
#
# table_frame.pack(
#     fill="both",
#     expand=True,
#     padx=15,
#     pady=10
# )
#
# columns = (
#     "ID",
#     "Name",
#     "Email",
#     "Department",
#     "Semester"
# )
#
# tree = ttk.Treeview(
#     table_frame,
#     columns=columns,
#     show="headings"
# )
#
# for column in columns:
#
#     tree.heading(
#         column,
#         text=column
#     )
#
#     tree.column(
#         column,
#         width=140
#     )
#
# tree.pack(
#     fill="both",
#     expand=True
# )
#
# tree.bind(
#     "<<TreeviewSelect>>",
#     select_student
# )
#
#
# # ================= BUTTONS =================
#
# button_frame = ttk.Frame(root)
#
# button_frame.pack(pady=10)
#
# ttk.Button(
#     button_frame,
#     text="Add Student",
#     command=add_student
# ).pack(side="left", padx=5)
#
# ttk.Button(
#     button_frame,
#     text="Update Student",
#     command=update_student
# ).pack(side="left", padx=5)
#
# ttk.Button(
#     button_frame,
#     text="Delete Student",
#     command=delete_student
# ).pack(side="left", padx=5)
#
# ttk.Button(
#     button_frame,
#     text="Clear Form",
#     command=clear_form
# ).pack(side="left", padx=5)
#
#
# # ================= START =================
#
# load_students()
#
#
# def close_application():
#
#     connection.close()
#     root.destroy()
#
#
# root.protocol(
#     "WM_DELETE_WINDOW",
#     close_application
# )
#
# root.mainloop()
