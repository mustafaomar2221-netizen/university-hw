import tkinter as tk
from tkinter import ttk


class CourseRegistration:
    def __init__(self, root):
        root.title("Course Registration")
        root.geometry("620x640")
        root.minsize(460, 550)
        root.columnconfigure(0, weight=1)
        root.rowconfigure(1, weight=1)

        self.student_id = tk.StringVar()
        self.name = tk.StringVar()
        self.department = tk.StringVar()
        self.semester = tk.StringVar()
        self.mode = tk.StringVar(value="On Campus")
        self.priority = tk.IntVar(value=3)
        self.preferences = {
            "Email updates": tk.BooleanVar(),
            "SMS reminders": tk.BooleanVar(),
            "Group study": tk.BooleanVar(),
        }

        student = ttk.LabelFrame(root, text="Student", padding=8)
        student.grid(row=0, column=0, sticky="ew", padx=12, pady=5)
        student.columnconfigure(1, weight=1)

        for row, (label, variable) in enumerate(
            (("Student ID", self.student_id), ("Name", self.name),
             ("Department", self.department))
        ):
            ttk.Label(student, text=label).grid(
                row=row, column=0, sticky="w", padx=(0, 8), pady=2
            )
            ttk.Entry(student, textvariable=variable).grid(
                row=row, column=1, sticky="ew", pady=2
            )

        courses = ttk.LabelFrame(root, text="Courses", padding=8)
        courses.grid(row=1, column=0, sticky="nsew", padx=12, pady=5)
        courses.columnconfigure(0, weight=1)
        courses.rowconfigure(0, weight=1)

        self.course_list = tk.Listbox(
            courses, height=4, selectmode=tk.MULTIPLE, exportselection=False
        )
        scrollbar = ttk.Scrollbar(courses, command=self.course_list.yview)
        self.course_list.configure(yscrollcommand=scrollbar.set)
        self.course_list.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.course_list.insert(
            tk.END, "CS201 - Python", "CS202 - Databases", "CS203 - Networks",
            "CS204 - Web Design", "CS205 - Algorithms", "CS206 - Software Engineering",
            "CS207 - Operating Systems", "CS208 - Data Structures",
        )

        settings = ttk.LabelFrame(root, text="Registration Options", padding=8)
        settings.grid(row=2, column=0, sticky="ew", padx=12, pady=5)

        semester_row = ttk.Frame(settings)
        semester_row.pack(fill="x")
        ttk.Label(semester_row, text="Semester").pack(side="left", padx=(0, 8))
        ttk.Combobox(
            semester_row, textvariable=self.semester, state="readonly",
            values=[f"Semester {number}" for number in range(1, 9)],
        ).pack(side="left", fill="x", expand=True)

        modes = ttk.Frame(settings)
        modes.pack(fill="x", pady=4)
        for option in ("On Campus", "Online", "Hybrid"):
            ttk.Radiobutton(modes, text=option, value=option, variable=self.mode).pack(
                side="left", padx=(0, 6)
            )

        preferences = ttk.Frame(settings)
        preferences.pack(fill="x")
        for option, variable in self.preferences.items():
            ttk.Checkbutton(preferences, text=option, variable=variable).pack(
                side="left", padx=(0, 6)
            )

        tk.Scale(
            settings, from_=1, to=5, label="Priority",
            orient="horizontal", variable=self.priority,
        ).pack(fill="x")

        actions = ttk.Frame(root)
        actions.grid(row=3, column=0, sticky="ew", padx=12, pady=5)

        for label, command in (
            ("Register", self.register), ("Clear", self.clear), ("Exit", root.destroy)
        ):
            ttk.Button(actions, text=label, command=command).pack(side="left", padx=(0, 6))

        self.summary = tk.Text(root, height=7, width=32, wrap="word", state=tk.DISABLED)
        self.summary.grid(row=4, column=0, sticky="ew", padx=12, pady=(0, 10))

    def show_summary(self, text):
        self.summary.configure(state=tk.NORMAL)
        self.summary.delete("1.0", tk.END)
        self.summary.insert("1.0", text)
        self.summary.configure(state=tk.DISABLED)

    def register(self):
        student_id = self.student_id.get().strip()
        name = self.name.get().strip()
        department = self.department.get().strip()
        semester = self.semester.get()
        courses = [self.course_list.get(index) for index in self.course_list.curselection()]

        if not all((student_id, name, department, semester, courses)):
            self.show_summary("Complete the student information and select a semester and course.")
            return

        preferences = [name for name, variable in self.preferences.items() if variable.get()]
        self.show_summary(
            f"Student: {name} ({student_id})\nDepartment: {department}\n"
            f"Semester: {semester} | Study mode: {self.mode.get()}\n"
            f"Priority: {self.priority.get()}/5\n"
            f"Preferences: {', '.join(preferences) or 'None'}\n"
            f"Courses: {', '.join(courses)}"
        )

    def clear(self):
        for variable in (self.student_id, self.name, self.department, self.semester):
            variable.set("")
        self.mode.set("On Campus")
        self.priority.set(3)
        for variable in self.preferences.values():
            variable.set(False)
        self.course_list.selection_clear(0, tk.END)
        self.show_summary("")


if __name__ == "__main__":
    root = tk.Tk()
    app = CourseRegistration(root)
    root.mainloop()