import tkinter as tk


class PersonalInformationForm:
    def __init__(self, window):
        self.window = window
        self.window.title("Personal Information Form")
        self.window.geometry("500x390")
        self.window.minsize(360, 350)
        self.entries = {}
        self.status = tk.StringVar(value="Ready")

        header = tk.Frame(window, bg="#dceafa")
        header.pack(fill="x")

        tk.Label(
            header,
            text="Personal Information",
            font=("Arial", 17, "bold"),
            bg="#dceafa",
        ).pack(pady=12)

        form = tk.Frame(window)
        form.pack(fill="both", expand=True, padx=16, pady=12)
        form.columnconfigure(1, weight=1)

        fields = [
            "Full Name",
            "Student ID",
            "Email",
            "Department",
            "Semester",
            "Phone",
        ]

        for row, field in enumerate(fields):
            tk.Label(form, text=field).grid(
                row=row, column=0, sticky="w", padx=(0, 12), pady=6
            )

            entry = tk.Entry(form)
            entry.grid(row=row, column=1, sticky="ew", pady=6)
            self.entries[field] = entry

        buttons = tk.Frame(form)
        buttons.grid(row=len(fields), column=0, columnspan=2, sticky="w", pady=12)

        tk.Button(buttons, text="Save", width=8, command=self.save_information).pack(
            side="left", padx=(0, 6)
        )
        tk.Button(buttons, text="Clear", width=8, command=self.clear_form).pack(
            side="left", padx=(0, 6)
        )
        tk.Button(buttons, text="Exit", width=8, command=self.window.destroy).pack(
            side="left"
        )

        footer = tk.Frame(window, bg="#eeeeee")
        footer.pack(fill="x")
        tk.Label(footer, textvariable=self.status, bg="#eeeeee").pack(
            anchor="w", padx=16, pady=6
        )

        self.entries["Full Name"].focus_set()

    def save_information(self):
        print("\nPersonal information")
        for field, entry in self.entries.items():
            print(f"{field}: {entry.get().strip()}")

        self.status.set("Information printed to the console.")

    def clear_form(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

        self.status.set("Form cleared.")
        self.entries["Full Name"].focus_set()


if __name__ == "__main__":
    window = tk.Tk()
    app = PersonalInformationForm(window)
    window.mainloop()
