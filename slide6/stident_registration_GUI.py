import tkinter as tk


class StudentRegistration:
    def __init__(self, root):
        self.root = root
        root.title("Student Registration")
        root.geometry("530x520")
        root.minsize(400, 480)

        self.entries = {}
        self.records = {}
        self.status = tk.StringVar(value="Ready")

        header = tk.Frame(root, bg="#dceafa")
        header.pack(fill="x")
        tk.Label(
            header,
            text="Student Registration",
            bg="#dceafa",
            font=("Arial", 17, "bold"),
        ).pack(pady=10)

        personal = tk.LabelFrame(root, text="Personal Information", padx=10, pady=5)
        personal.pack(fill="x", padx=14, pady=(10, 5))
        self.add_fields(personal, ("Student ID", "Full Name", "Email", "Phone"))

        academic = tk.LabelFrame(root, text="Academic Information", padx=10, pady=5)
        academic.pack(fill="x", padx=14, pady=5)
        self.add_fields(academic, ("Department", "Semester"))

        notes_frame = tk.LabelFrame(root, text="Notes", padx=10, pady=5)
        notes_frame.pack(fill="both", expand=True, padx=14, pady=5)
        notes_frame.columnconfigure(0, weight=1)
        notes_frame.rowconfigure(0, weight=1)

        self.notes = tk.Text(notes_frame, width=30, height=3, wrap="word")
        self.notes.grid(row=0, column=0, sticky="nsew")

        actions = tk.Frame(root)
        actions.pack(fill="x", padx=14, pady=6)

        for text, command in (
            ("Save", self.save),
            ("Clear", self.clear),
            ("Exit", root.destroy),
        ):
            tk.Button(actions, text=text, width=8, command=command).pack(
                side="left", padx=(0, 6)
            )

        status_frame = tk.Frame(root)
        status_frame.pack(fill="x", padx=14, pady=(0, 8))
        tk.Label(status_frame, textvariable=self.status).pack(anchor="w")

    def add_fields(self, frame, fields):
        frame.columnconfigure(1, weight=1)

        for row, field in enumerate(fields):
            tk.Label(frame, text=field).grid(
                row=row, column=0, sticky="w", padx=(0, 10), pady=3
            )
            entry = tk.Entry(frame)
            entry.grid(row=row, column=1, sticky="ew", pady=3)
            self.entries[field] = entry

    def save(self):
        record = {field: entry.get().strip() for field, entry in self.entries.items()}

        for field, value in record.items():
            if not value:
                self.status.set(f"{field} is required.")
                self.entries[field].focus_set()
                return

        semester = record["Semester"]
        if not semester.isdecimal() or semester.strip("0") == "":
            self.status.set("Semester must be a positive whole number.")
            self.entries["Semester"].focus_set()
            return

        student_id = record["Student ID"]
        if student_id in self.records:
            self.status.set(f"Student ID {student_id} is already registered.")
            self.entries["Student ID"].focus_set()
            return

        record["Notes"] = self.notes.get("1.0", "end-1c").strip()
        self.records[student_id] = record
        self.status.set(f"Student {student_id} registered successfully.")

    def clear(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        self.notes.delete("1.0", tk.END)
        self.entries["Student ID"].focus_set()
        self.status.set("Form cleared.")


root = tk.Tk()
app = StudentRegistration(root)
root.mainloop()