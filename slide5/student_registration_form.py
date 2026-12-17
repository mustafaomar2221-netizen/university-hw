import tkinter as tk

window = tk.Tk()
window.title("Student Registration")
window.geometry("380x240")

fields = ["Student ID", "Name", "Department", "Semester"]
entries = {}

for row, field in enumerate(fields):
    tk.Label(window, text=field).grid(
        row=row, column=0, sticky="w", padx=12, pady=7
    )

    entry = tk.Entry(window, width=28)
    entry.grid(row=row, column=1, sticky="w", padx=12, pady=7)
    entries[field] = entry


def save_student():
    print("\nStudent information")
    for field, entry in entries.items():
        print(f"{field}: {entry.get().strip()}")


def clear_form():
    for entry in entries.values():
        entry.delete(0, tk.END)

    entries["Student ID"].focus_set()


tk.Button(window, text="Save", command=save_student).grid(
    row=4, column=0, sticky="w", padx=12, pady=10
)

tk.Button(window, text="Clear", command=clear_form).grid(
    row=4, column=1, sticky="w", padx=12, pady=10
)

entries["Student ID"].focus_set()
window.mainloop()