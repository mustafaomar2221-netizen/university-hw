import tkinter as tk
from tkinter import messagebox


class StudentForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Interactive Student Form")
        self.root.geometry("540x530")
        self.root.minsize(420, 470)

        self.entries = {}
        self.records = {}
        self.success_timer = None
        self.status = tk.StringVar(value="Ready")

        header = tk.Frame(root, bg="#dceafa")
        header.pack(fill="x")
        tk.Label(
            header,
            text="Student Registration",
            font=("Arial", 17, "bold"),
            bg="#dceafa",
        ).pack(pady=12)

        personal = tk.LabelFrame(root, text="Personal Information")
        personal.pack(fill="x", padx=14, pady=(10, 5))
        self.add_fields(personal, ("Student ID", "Full Name", "Email", "Phone"))

        academic = tk.LabelFrame(root, text="Academic Information")
        academic.pack(fill="x", padx=14, pady=5)
        self.add_fields(academic, ("Department", "Semester"))

        notes_frame = tk.LabelFrame(root, text="Notes")
        notes_frame.pack(fill="both", expand=True, padx=14, pady=5)
        notes_frame.columnconfigure(0, weight=1)
        notes_frame.rowconfigure(0, weight=1)

        self.notes = tk.Text(notes_frame, height=3, wrap="word")
        self.notes.grid(row=0, column=0, sticky="nsew", padx=8, pady=6)

        actions = tk.Frame(root)
        actions.pack(fill="x", padx=14, pady=6)

        for text, command in (
            ("Save", self.save),
            ("Clear", self.clear),
            ("Exit", self.close),
        ):
            tk.Button(actions, text=text, width=8, command=command).pack(
                side="left", padx=(0, 6)
            )

        tk.Label(root, textvariable=self.status).pack(anchor="w", padx=14, pady=6)

        self.field_order = list(self.entries)
        for field, entry in self.entries.items():
            entry.bind("<FocusOut>", lambda event, name=field: self.validate_field(name))
            entry.bind("<Return>", lambda event, name=field: self.handle_enter(name))

        # Enter در Notes خط تازه می‌سازد. Ctrl+S از هر بخش فرم ذخیره می‌کند.
        root.bind("<Control-s>", self.handle_save)
        root.bind("<Escape>", self.handle_clear)
        root.protocol("WM_DELETE_WINDOW", self.close)

        self.entries["Student ID"].focus_set()

    def add_fields(self, frame, fields):
        frame.columnconfigure(1, weight=1)

        for row, field in enumerate(fields):
            tk.Label(frame, text=field).grid(
                row=row, column=0, sticky="w", padx=8, pady=4
            )
            entry = tk.Entry(frame)
            entry.grid(row=row, column=1, sticky="ew", padx=8, pady=4)
            self.entries[field] = entry

    def field_error(self, field, value):
        if not value:
            return f"{field} is required."

        if field == "Semester" and (not value.isdecimal() or int(value) < 1):
            return "Semester must be a positive whole number."

        return ""

    def validate_field(self, field):
        value = self.entries[field].get().strip()
        error = self.field_error(field, value)

        if error:
            self.show_status(error)

        return not error

    def handle_enter(self, field):
        if self.validate_field(field):
            index = self.field_order.index(field)

            if index == len(self.field_order) - 1:
                self.save()
            else:
                next_field = self.field_order[index + 1]
                self.entries[next_field].focus_set()

        return "break"

    def handle_save(self, event):
        self.save()
        return "break"

    def handle_clear(self, event):
        self.clear()
        return "break"

    def save(self):
        record = {}

        for field, entry in self.entries.items():
            value = entry.get().strip()
            error = self.field_error(field, value)

            if error:
                entry.focus_set()
                self.show_status(error)
                return

            record[field] = value

        student_id = record["Student ID"]
        if student_id in self.records:
            self.entries["Student ID"].focus_set()
            self.show_status("This student ID is already registered.")
            return

        record["Notes"] = self.notes.get("1.0", "end-1c").strip()
        self.records[student_id] = record
        self.show_status(f"Student {student_id} saved for this session.", temporary=True)

    def clear(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

        self.notes.delete("1.0", tk.END)
        self.entries["Student ID"].focus_set()

        # پس از رویداد FocusOut، پیام پاک‌شدن فرم نمایش داده می‌شود.
        self.root.after_idle(self.show_status, "Form cleared.")

    def show_status(self, message, temporary=False):
        if self.success_timer is not None:
            self.root.after_cancel(self.success_timer)
            self.success_timer = None

        self.status.set(message)

        if temporary:
            self.success_timer = self.root.after(3000, self.clear_success_message)

    def clear_success_message(self):
        self.success_timer = None
        self.status.set("Ready")

    def close(self):
        if messagebox.askyesno("Exit", "Close the student form?", parent=self.root):
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentForm(root)
    root.mainloop()