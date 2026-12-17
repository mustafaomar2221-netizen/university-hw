import tkinter as tk
from tkinter import ttk


class StudentProfile:
    def __init__(self, root):
        root.title("Advanced Student Profile & Preferences")
        root.geometry("620x690")
        root.minsize(440, 610)
        root.columnconfigure(0, weight=1)
        root.rowconfigure(2, weight=1)

        self.name = tk.StringVar()
        self.student_id = tk.StringVar()
        self.department = tk.StringVar()
        self.mode = tk.StringVar()
        self.experience = tk.IntVar(value=0)
        self.profile = None
        self.contact = {
            "Email": tk.BooleanVar(),
            "SMS": tk.BooleanVar(),
            "Desktop": tk.BooleanVar(),
        }

        profile_box = ttk.LabelFrame(root, text="Student Profile", padding=8)
        profile_box.grid(row=0, column=0, sticky="ew", padx=12, pady=5)
        profile_box.columnconfigure(1, weight=1)

        ttk.Label(profile_box, text="Full Name").grid(row=0, column=0, sticky="w")
        self.name_entry = ttk.Entry(profile_box, textvariable=self.name)
        self.name_entry.grid(row=0, column=1, sticky="ew", padx=(8, 0), pady=3)

        ttk.Label(profile_box, text="Student ID").grid(row=1, column=0, sticky="w")
        self.id_entry = ttk.Entry(profile_box, textvariable=self.student_id)
        self.id_entry.grid(row=1, column=1, sticky="ew", padx=(8, 0), pady=3)

        ttk.Label(profile_box, text="Department").grid(row=2, column=0, sticky="w")
        self.department_box = ttk.Combobox(
            profile_box, textvariable=self.department, state="readonly",
            values=("Information Systems", "Software Engineering", "Computer Science"),
        )
        self.department_box.grid(row=2, column=1, sticky="ew", padx=(8, 0), pady=3)

        preferences = ttk.LabelFrame(root, text="Study and Notifications", padding=8)
        preferences.grid(row=1, column=0, sticky="ew", padx=12, pady=5)

        ttk.Label(preferences, text="Study mode").grid(row=0, column=0, sticky="w")
        for index, option in enumerate(("On Campus", "Online", "Hybrid")):
            ttk.Radiobutton(
                preferences, text=option, value=option, variable=self.mode
            ).grid(row=1, column=index, sticky="w", padx=(0, 8))

        ttk.Label(preferences, text="Notifications").grid(
            row=2, column=0, sticky="w", pady=(6, 0)
        )
        for index, (method, variable) in enumerate(self.contact.items()):
            ttk.Checkbutton(preferences, text=method, variable=variable).grid(
                row=3, column=index, sticky="w", padx=(0, 8)
            )

        skills_box = ttk.LabelFrame(root, text="Skills and Experience", padding=8)
        skills_box.grid(row=2, column=0, sticky="nsew", padx=12, pady=5)
        skills_box.columnconfigure(0, weight=1)
        skills_box.rowconfigure(1, weight=1)

        tk.Scale(
            skills_box, label="Programming experience", from_=0, to=10,
            orient="horizontal", variable=self.experience,
        ).grid(row=0, column=0, columnspan=2, sticky="ew")

        self.skills = tk.Listbox(
            skills_box, selectmode=tk.MULTIPLE, exportselection=False, height=4
        )
        scroll = ttk.Scrollbar(skills_box, orient="vertical", command=self.skills.yview)
        self.skills.configure(yscrollcommand=scroll.set)
        self.skills.grid(row=1, column=0, sticky="nsew")
        scroll.grid(row=1, column=1, sticky="ns")
        self.skills.insert(
            tk.END, "Python", "SQL", "HTML", "CSS",
            "JavaScript", "Git", "Networking", "Data Analysis",
        )

        actions = ttk.Frame(root)
        actions.grid(row=3, column=0, sticky="ew", padx=12, pady=5)
        for label, command in (
            ("Save", self.save), ("Clear", self.clear), ("Exit", root.destroy)
        ):
            ttk.Button(actions, text=label, command=command).pack(side="left", padx=(0, 6))

        self.summary = tk.Text(root, height=8, width=35, wrap="word", state=tk.DISABLED)
        self.summary.grid(row=4, column=0, sticky="ew", padx=12, pady=(0, 8))
        self.name_entry.focus_set()

    def show_message(self, message):
        self.summary.configure(state=tk.NORMAL)
        self.summary.delete("1.0", tk.END)
        self.summary.insert("1.0", message)
        self.summary.configure(state=tk.DISABLED)

    def save(self):
        name = self.name.get().strip()
        student_id = self.student_id.get().strip()
        department = self.department.get()
        mode = self.mode.get()
        skills = [self.skills.get(index) for index in self.skills.curselection()]

        for value, message, widget in (
            (name, "Enter the student's full name.", self.name_entry),
            (student_id, "Enter the student ID.", self.id_entry),
            (department, "Select a department.", self.department_box),
            (mode, "Select a study mode.", None),
            (skills, "Select at least one skill.", self.skills),
        ):
            if not value:
                self.show_message(message)
                if widget is not None:
                    widget.focus_set()
                return

        notifications = [method for method, variable in self.contact.items() if variable.get()]
        self.profile = {
            "Full Name": name,
            "Student ID": student_id,
            "Department": department,
            "Study Mode": mode,
            "Notifications": ", ".join(notifications) or "None",
            "Experience": f"{self.experience.get()}/10",
            "Skills": ", ".join(skills),
        }

        details = "\n".join(f"{label}: {value}" for label, value in self.profile.items())
        self.show_message(f"Profile saved for this session.\n{details}")

    def clear(self):
        for variable in (self.name, self.student_id, self.department, self.mode):
            variable.set("")
        self.experience.set(0)
        for variable in self.contact.values():
            variable.set(False)
        self.skills.selection_clear(0, tk.END)
        self.show_message("Form cleared.")
        self.name_entry.focus_set()


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentProfile(root)
    root.mainloop()


# Entry برای نام و شناسه استفاده شده است. Combobox فقط دیپارتمنت‌های مشخص را می‌پذیرد.
# Radiobutton برای انتخاب یک روش مطالعه و Checkbutton برای چند اعلان مستقل است.
# Scale درجهٔ تجربه را تنظیم می‌کند. Listbox و Scrollbar انتخاب چند مهارت را آسان می‌کنند.
# LabelFrame بخش‌ها را گروه‌بندی می‌کند و وزن سطر و ستون به لیست مهارت‌ها فضای اضافی می‌دهد.
# برای عکس تحویل، یک بار فرم خالی را Save کن و سپس با داده‌های نمونه از خلاصهٔ موفق عکس بگیر.