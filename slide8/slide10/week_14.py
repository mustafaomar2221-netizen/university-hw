# Integrated Mini Project — Student Management System
#
#
# import tkinter as tk
# from tkinter import ttk, messagebox, filedialog
# import sqlite3
# import csv
#
# DATABASE = "student_management.db"
#
#
# # =====================================
# # DATABASE LAYER
# # =====================================
#
# def initialize_database():
#
#     with sqlite3.connect(DATABASE) as connection:
#
#         connection.execute("""
#         CREATE TABLE IF NOT EXISTS students (
#
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#
#             student_id TEXT UNIQUE NOT NULL,
#
#             name TEXT NOT NULL,
#
#             email TEXT UNIQUE NOT NULL,
#
#             department TEXT NOT NULL,
#
#             semester INTEGER NOT NULL
#                 CHECK(semester BETWEEN 1 AND 8)
#
#         )
#         """)
#
#
# def get_all_students(search=""):
#
#     with sqlite3.connect(DATABASE) as connection:
#
#         return connection.execute("""
#         SELECT id, student_id, name, email,
#                department, semester
#         FROM students
#         WHERE name LIKE ?
#         ORDER BY id DESC
#         """, (f"%{search}%",)).fetchall()
#
#
# def create_student(data):
#
#     with sqlite3.connect(DATABASE) as connection:
#
#         connection.execute("""
#         INSERT INTO students
#         (student_id, name, email, department, semester)
#         VALUES (?, ?, ?, ?, ?)
#         """, data)
#
#
# def update_student(student_id, data):
#
#     with sqlite3.connect(DATABASE) as connection:
#
#         cursor = connection.execute("""
#         UPDATE students
#         SET student_id = ?,
#             name = ?,
#             email = ?,
#             department = ?,
#             semester = ?
#         WHERE id = ?
#         """, (*data, student_id))
#
#         if cursor.rowcount == 0:
#             raise ValueError("Student record not found")
#
#
# def delete_student(student_id):
#
#     with sqlite3.connect(DATABASE) as connection:
#
#         cursor = connection.execute("""
#         DELETE FROM students
#         WHERE id = ?
#         """, (student_id,))
#
#         if cursor.rowcount == 0:
#             raise ValueError("Student record not found")
#
#
# # =====================================
# # MAIN APPLICATION
# # =====================================
#
# class StudentManagementSystem:
#
#     def __init__(self, root):
#
#         self.root = root
#
#         self.root.title("Student Management System")
#
#         self.root.geometry("1050x700")
#
#         self.root.minsize(850, 600)
#
#         self.selected_id = None
#
#         # Variables
#         self.student_id_var = tk.StringVar()
#         self.name_var = tk.StringVar()
#         self.email_var = tk.StringVar()
#         self.department_var = tk.StringVar()
#         self.semester_var = tk.StringVar()
#
#         self.search_var = tk.StringVar()
#
#         # Build interface
#         self.create_interface()
#
#         # Search automatically
#         self.search_var.trace_add(
#             "write",
#             self.search_students
#         )
#
#         # Initial records
#         self.refresh_table()
#
#         self.root.protocol(
#             "WM_DELETE_WINDOW",
#             self.close_application
#         )
#
#
#     # =================================
#     # INTERFACE
#     # =================================
#
#     def create_interface(self):
#
#         # Main container
#         main_frame = ttk.Frame(
#             self.root,
#             padding=15
#         )
#
#         main_frame.pack(
#             fill="both",
#             expand=True
#         )
#
#         main_frame.columnconfigure(0, weight=1)
#         main_frame.rowconfigure(2, weight=1)
#
#         # Title
#         ttk.Label(
#             main_frame,
#             text="Student Management System",
#             font=("Arial", 22, "bold")
#         ).grid(
#             row=0,
#             column=0,
#             pady=15
#         )
#
#
#         # Student form
#         form_frame = ttk.LabelFrame(
#             main_frame,
#             text="Student Information",
#             padding=15
#         )
#
#         form_frame.grid(
#             row=1,
#             column=0,
#             sticky="ew",
#             pady=10
#         )
#
#         for column in range(4):
#             form_frame.columnconfigure(column, weight=1)
#
#
#         # Student ID
#         ttk.Label(
#             form_frame,
#             text="Student ID"
#         ).grid(row=0, column=0, sticky="w", pady=5)
#
#         ttk.Entry(
#             form_frame,
#             textvariable=self.student_id_var
#         ).grid(
#             row=1,
#             column=0,
#             sticky="ew",
#             padx=5
#         )
#
#
#         # Name
#         ttk.Label(
#             form_frame,
#             text="Full Name"
#         ).grid(row=0, column=1, sticky="w", pady=5)
#
#         ttk.Entry(
#             form_frame,
#             textvariable=self.name_var
#         ).grid(
#             row=1,
#             column=1,
#             sticky="ew",
#             padx=5
#         )
#
#
#         # Email
#         ttk.Label(
#             form_frame,
#             text="Email"
#         ).grid(row=0, column=2, sticky="w", pady=5)
#
#         ttk.Entry(
#             form_frame,
#             textvariable=self.email_var
#         ).grid(
#             row=1,
#             column=2,
#             sticky="ew",
#             padx=5
#         )
#
#
#         # Department
#         ttk.Label(
#             form_frame,
#             text="Department"
#         ).grid(row=2, column=0, sticky="w", pady=10)
#
#         ttk.Combobox(
#             form_frame,
#             textvariable=self.department_var,
#             values=[
#                 "Computer Science",
#                 "Information Systems",
#                 "Software Engineering",
#                 "Artificial Intelligence",
#                 "Cyber Security"
#             ],
#             state="readonly"
#         ).grid(
#             row=3,
#             column=0,
#             sticky="ew",
#             padx=5
#         )
#
#
#         # Semester
#         ttk.Label(
#             form_frame,
#             text="Semester"
#         ).grid(row=2, column=1, sticky="w", pady=10)
#
#         ttk.Combobox(
#             form_frame,
#             textvariable=self.semester_var,
#             values=[str(i) for i in range(1, 9)],
#             state="readonly"
#         ).grid(
#             row=3,
#             column=1,
#             sticky="ew",
#             padx=5
#         )
#
#
#         # Search
#         ttk.Label(
#             form_frame,
#             text="Search by name"
#         ).grid(row=2, column=2, sticky="w", pady=10)
#
#         ttk.Entry(
#             form_frame,
#             textvariable=self.search_var
#         ).grid(
#             row=3,
#             column=2,
#             sticky="ew",
#             padx=5
#         )
#
#
#         # Buttons
#         button_frame = ttk.Frame(form_frame)
#
#         button_frame.grid(
#             row=4,
#             column=0,
#             columnspan=4,
#             pady=15
#         )
#
#         ttk.Button(
#             button_frame,
#             text="Add Student",
#             command=self.add_student
#         ).pack(side="left", padx=5)
#
#         ttk.Button(
#             button_frame,
#             text="Update",
#             command=self.update_student
#         ).pack(side="left", padx=5)
#
#         ttk.Button(
#             button_frame,
#             text="Delete",
#             command=self.delete_student
#         ).pack(side="left", padx=5)
#
#         ttk.Button(
#             button_frame,
#             text="Clear",
#             command=self.clear_form
#         ).pack(side="left", padx=5)
#
#
#         # =================================
#         # TABLE
#         # =================================
#
#         table_frame = ttk.LabelFrame(
#             main_frame,
#             text="Registered Students",
#             padding=10
#         )
#
#         table_frame.grid(
#             row=2,
#             column=0,
#             sticky="nsew",
#             pady=10
#         )
#
#         table_frame.columnconfigure(0, weight=1)
#         table_frame.rowconfigure(0, weight=1)
#
#
#         columns = (
#             "ID",
#             "Student ID",
#             "Name",
#             "Email",
#             "Department",
#             "Semester"
#         )
#
#         self.tree = ttk.Treeview(
#             table_frame,
#             columns=columns,
#             show="headings",
#             selectmode="extended"
#         )
#
#         for column in columns:
#
#             self.tree.heading(
#                 column,
#                 text=column
#             )
#
#             self.tree.column(
#                 column,
#                 width=130,
#                 minwidth=90
#             )
#
#
#         # Vertical scrollbar
#         scrollbar = ttk.Scrollbar(
#             table_frame,
#             orient="vertical",
#             command=self.tree.yview
#         )
#
#         self.tree.configure(
#             yscrollcommand=scrollbar.set
#         )
#
#         self.tree.grid(
#             row=0,
#             column=0,
#             sticky="nsew"
#         )
#
#         scrollbar.grid(
#             row=0,
#             column=1,
#             sticky="ns"
#         )
#
#
#         self.tree.bind(
#             "<<TreeviewSelect>>",
#             self.select_student
#         )
#
#
#         # =================================
#         # BOTTOM ACTIONS
#         # =================================
#
#         bottom_frame = ttk.Frame(main_frame)
#
#         bottom_frame.grid(
#             row=3,
#             column=0,
#             pady=10
#         )
#
#         ttk.Button(
#             bottom_frame,
#             text="Refresh",
#             command=self.refresh_table
#         ).pack(side="left", padx=8)
#
#         ttk.Button(
#             bottom_frame,
#             text="Export Selected CSV",
#             command=self.export_selected
#         ).pack(side="left", padx=8)
#
#         ttk.Button(
#             bottom_frame,
#             text="Exit",
#             command=self.close_application
#         ).pack(side="left", padx=8)
#
#
#         self.status_label = ttk.Label(
#             main_frame,
#             text="Ready",
#             foreground="green"
#         )
#
#         self.status_label.grid(
#             row=4,
#             column=0,
#             pady=5
#         )
#
#
#     # =================================
#     # VALIDATION
#     # =================================
#
#     def validate_form(self):
#
#         student_id = self.student_id_var.get().strip()
#         name = self.name_var.get().strip()
#         email = self.email_var.get().strip()
#         department = self.department_var.get()
#         semester = self.semester_var.get()
#
#         if not all([
#             student_id,
#             name,
#             email,
#             department,
#             semester
#         ]):
#
#             messagebox.showwarning(
#                 "Validation Error",
#                 "All fields are required!"
#             )
#
#             return False
#
#         if "@" not in email or "." not in email.split("@")[-1]:
#
#             messagebox.showwarning(
#                 "Validation Error",
#                 "Enter a valid email address!"
#             )
#
#             return False
#
#         return True
#
#
#     def collect_data(self):
#
#         return (
#             self.student_id_var.get().strip(),
#             self.name_var.get().strip(),
#             self.email_var.get().strip(),
#             self.department_var.get(),
#             int(self.semester_var.get())
#         )
#
#
#     # =================================
#     # CREATE
#     # =================================
#
#     def add_student(self):
#
#         if not self.validate_form():
#             return
#
#         try:
#
#             create_student(self.collect_data())
#
#             self.status_label.config(
#                 text="Student added successfully!",
#                 foreground="green"
#             )
#
#             self.clear_form()
#             self.refresh_table()
#
#         except sqlite3.IntegrityError as error:
#
#             self.show_database_error(error)
#
#         except sqlite3.Error as error:
#
#             self.show_database_error(error)
#
#
#     # =================================
#     # READ
#     # =================================
#
#     def refresh_table(self):
#
#         for item in self.tree.get_children():
#             self.tree.delete(item)
#
#         try:
#
#             records = get_all_students(
#                 self.search_var.get()
#             )
#
#             for student in records:
#
#                 self.tree.insert(
#                     "",
#                     tk.END,
#                     values=student
#                 )
#
#             self.status_label.config(
#                 text=f"Total records: {len(records)}",
#                 foreground="green"
#             )
#
#         except sqlite3.Error as error:
#
#             self.show_database_error(error)
#
#
#     # =================================
#     # SELECT RECORD
#     # =================================
#
#     def select_student(self, event=None):
#
#         selected = self.tree.selection()
#
#         if not selected:
#             return
#
#         values = self.tree.item(
#             selected[0],
#             "values"
#         )
#
#         self.selected_id = int(values[0])
#
#         self.student_id_var.set(values[1])
#         self.name_var.set(values[2])
#         self.email_var.set(values[3])
#         self.department_var.set(values[4])
#         self.semester_var.set(str(values[5]))
#
#
#     # =================================
#     # UPDATE
#     # =================================
#
#     def update_student(self):
#
#         if self.selected_id is None:
#
#             messagebox.showwarning(
#                 "Selection",
#                 "Select a student first!"
#             )
#
#             return
#
#         if not self.validate_form():
#             return
#
#         try:
#
#             update_student(
#                 self.selected_id,
#                 self.collect_data()
#             )
#
#             self.status_label.config(
#                 text="Student updated successfully!",
#                 foreground="green"
#             )
#
#             self.clear_form()
#             self.refresh_table()
#
#         except sqlite3.IntegrityError as error:
#
#             self.show_database_error(error)
#
#         except (sqlite3.Error, ValueError) as error:
#
#             self.show_database_error(error)
#
#
#     # =================================
#     # DELETE
#     # =================================
#
#     def delete_student(self):
#
#         selected = self.tree.selection()
#
#         if not selected:
#
#             messagebox.showwarning(
#                 "Selection",
#                 "Select a student to delete!"
#             )
#
#             return
#
#         if not messagebox.askyesno(
#             "Confirm Delete",
#             "Delete the selected student records?"
#         ):
#             return
#
#         try:
#
#             with sqlite3.connect(DATABASE) as connection:
#
#                 for item in selected:
#
#                     student_id = int(
#                         self.tree.item(
#                             item,
#                             "values"
#                         )[0]
#                     )
#
#                     connection.execute(
#                         "DELETE FROM students WHERE id = ?",
#                         (student_id,)
#                     )
#
#             self.clear_form()
#             self.refresh_table()
#
#             self.status_label.config(
#                 text="Selected records deleted!",
#                 foreground="green"
#             )
#
#         except sqlite3.Error as error:
#
#             self.show_database_error(error)
#
#
#     # =================================
#     # CLEAR
#     # =================================
#
#     def clear_form(self):
#
#         self.selected_id = None
#
#         self.student_id_var.set("")
#         self.name_var.set("")
#         self.email_var.set("")
#         self.department_var.set("")
#         self.semester_var.set("")
#
#         for item in self.tree.selection():
#
#             self.tree.selection_remove(item)
#
#
#     # =================================
#     # SEARCH
#     # =================================
#
#     def search_students(self, *args):
#
#         self.refresh_table()
#
#
#     # =================================
#     # CSV EXPORT
#     # =================================
#
#     def export_selected(self):
#
#         selected = self.tree.selection()
#
#         if not selected:
#
#             messagebox.showwarning(
#                 "Export",
#                 "Select at least one student!"
#             )
#
#             return
#
#         file_path = filedialog.asksaveasfilename(
#             defaultextension=".csv",
#             filetypes=[("CSV Files", "*.csv")]
#         )
#
#         if not file_path:
#             return
#
#         try:
#
#             with open(
#                 file_path,
#                 "w",
#                 newline="",
#                 encoding="utf-8"
#             ) as file:
#
#                 writer = csv.writer(file)
#
#                 writer.writerow([
#                     "ID",
#                     "Student ID",
#                     "Name",
#                     "Email",
#                     "Department",
#                     "Semester"
#                 ])
#
#                 for item in selected:
#
#                     writer.writerow(
#                         self.tree.item(
#                             item,
#                             "values"
#                         )
#                     )
#
#             messagebox.showinfo(
#                 "Export",
#                 "Selected students exported successfully!"
#             )
#
#         except OSError as error:
#
#             messagebox.showerror(
#                 "Export Error",
#                 str(error)
#             )
#
#
#     # =================================
#     # ERROR HANDLING
#     # =================================
#
#     def show_database_error(self, error):
#
#         error_text = str(error)
#
#         if "UNIQUE constraint failed" in error_text:
#
#             messagebox.showerror(
#                 "Duplicate Record",
#                 "Student ID or email already exists!"
#             )
#
#         else:
#
#             messagebox.showerror(
#                 "Database Error",
#                 error_text
#             )
#
#
#     # =================================
#     # EXIT
#     # =================================
#
#     def close_application(self):
#
#         if messagebox.askyesno(
#             "Exit",
#             "Are you sure you want to exit?"
#         ):
#
#             self.root.destroy()
#
#
# # =====================================
# # START APPLICATION
# # =====================================
#
# initialize_database()
#
# root = tk.Tk()
#
# app = StudentManagementSystem(root)
#
# root.mainloop()
