from pathlib import Path
import tkinter as tk


class EmployeeRegistration:
    def __init__(self, root):
        self.root = root
        self.entries = {}
        self.employees = {}
        root.title("Employee Registration")
        root.geometry("560x470")
        root.minsize(420, 400)

        # چهار Frame با pack زیر هم می‌آیند. grid فقط داخل فرم استفاده می‌شود.
        header = tk.Frame(root, bg="#dceafa")
        header.pack(fill="x")

        logo_path = Path("logo.png")
        if logo_path.is_file():
            original = tk.PhotoImage(file=str(logo_path))
            scale = max(1, (max(original.width(), original.height()) + 39) // 40)
            self.logo = original.subsample(scale)
        else:
            self.logo = tk.PhotoImage(width=36, height=36)
            self.logo.put("#315a82", to=(0, 0, 36, 36))
            self.logo.put("#ffffff", to=(8, 9, 28, 12))
            self.logo.put("#ffffff", to=(8, 16, 28, 19))
            self.logo.put("#ffffff", to=(8, 23, 23, 26))

        tk.Label(header, image=self.logo, bg="#dceafa").pack(
            side="left", padx=(14, 0), pady=8
        )
        tk.Label(
            header,
            text="Employee Registration",
            bg="#dceafa",
            font=("Arial", 17, "bold"),
        ).pack(side="left", padx=12, pady=10)

        form = tk.Frame(root)
        form.pack(fill="both", expand=True, padx=16, pady=10)
        form.columnconfigure(1, weight=1)
        form.rowconfigure(5, weight=1)  # فضای عمودی اضافی به Address می‌رسد.

        label_font = ("Arial", 10)
        fields = ("Employee ID", "Name", "Email", "Phone", "Position")

        for row, field in enumerate(fields):
            tk.Label(form, text=field, font=label_font).grid(
                row=row, column=0, sticky="w", padx=(0, 12), pady=5
            )
            entry = tk.Entry(form, font=label_font)
            entry.grid(row=row, column=1, sticky="ew", pady=5)
            self.entries[field] = entry

        tk.Label(form, text="Address", font=label_font).grid(
            row=5, column=0, sticky="nw", pady=5
        )
        self.address = tk.Text(form, height=4, width=26, wrap="word", font=label_font)
        self.address.grid(row=5, column=1, sticky="nsew", pady=5)

        actions = tk.Frame(root)
        actions.pack(fill="x", padx=16, pady=(0, 8))

        for text, command in (
            ("Save", self.save),
            ("Clear", self.clear),
            ("Exit", root.destroy),
        ):
            tk.Button(actions, text=text, width=8, command=command).pack(
                side="left", padx=(0, 6)
            )

        status_frame = tk.Frame(root, bg="#eeeeee")
        status_frame.pack(fill="x")
        self.status = tk.Label(status_frame, text="Ready", bg="#eeeeee", anchor="w")
        self.status.pack(fill="x", padx=16, pady=6)

        self.entries["Employee ID"].focus_set()

    def save(self):
        record = {field: entry.get().strip() for field, entry in self.entries.items()}
        record["Address"] = self.address.get("1.0", "end-1c").strip()

        for field, value in record.items():
            if not value:
                self.status.configure(text=f"{field} is required.", fg="#a02525")
                widget = self.address if field == "Address" else self.entries[field]
                widget.focus_set()
                return

        employee_id = record["Employee ID"]
        if employee_id in self.employees:
            self.status.configure(text="Employee ID already exists.", fg="#a02525")
            self.entries["Employee ID"].focus_set()
            return

        self.employees[employee_id] = record
        self.status.configure(
            text=f"Employee {employee_id} saved for this session.", fg="#17633a"
        )

        for field, value in record.items():
            print(f"{field}: {value}")

    def clear(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        self.address.delete("1.0", tk.END)
        self.entries["Employee ID"].focus_set()
        self.status.configure(text="Form cleared.", fg="#333333")


if __name__ == "__main__":
    root = tk.Tk()
    app = EmployeeRegistration(root)
    root.mainloop()

# برای عکس تحویل، یک بار فرم خالی را Save کن تا پیام خطا دیده شود.
# سپس فرم را با داده‌های نمونه پُر کن و پس از Save از پیام موفقیت عکس بگیر.
# متن تمرین ۷ در پیام نیامده است.