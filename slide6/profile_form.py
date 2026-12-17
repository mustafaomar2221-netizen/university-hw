import tkinter as tk

root = tk.Tk()
root.title("Profile Form")
root.geometry("460x380")
root.minsize(360, 340)

header = tk.Frame(root, bg="#dceafa")
header.pack(fill="x")
tk.Label(
    header, text="Student Profile", bg="#dceafa", font=("Arial", 17, "bold")
).pack(pady=10)

form = tk.Frame(root)
form.pack(fill="both", expand=True, padx=16, pady=10)
form.columnconfigure(1, weight=1)
form.rowconfigure(4, weight=1)

entries = {}
fields = ("Full Name", "Student ID", "Email", "Phone")

for row, field in enumerate(fields):
    tk.Label(form, text=field).grid(row=row, column=0, sticky="w", padx=(0, 10), pady=4)
    entry = tk.Entry(form)
    entry.grid(row=row, column=1, sticky="ew", pady=4)
    entries[field] = entry

tk.Label(form, text="Address").grid(row=4, column=0, sticky="nw", pady=4)
address = tk.Text(form, width=24, height=4, wrap="word")
address.grid(row=4, column=1, sticky="nsew", pady=4)

actions = tk.Frame(root)
actions.pack(fill="x", padx=16, pady=(0, 8))

status = tk.StringVar(value="Ready")
tk.Label(root, textvariable=status).pack(anchor="w", padx=16, pady=(0, 8))


def save_profile():
    profile = {field: entry.get().strip() for field, entry in entries.items()}
    profile["Address"] = address.get("1.0", "end-1c").strip()
    print(profile)
    status.set("Profile saved for this session. Details printed to the console.")


def clear_profile():
    for entry in entries.values():
        entry.delete(0, tk.END)
    address.delete("1.0", tk.END)
    entries["Full Name"].focus_set()
    status.set("Form cleared.")


tk.Button(actions, text="Save", command=save_profile).pack(side="left", padx=(0, 6))
tk.Button(actions, text="Clear", command=clear_profile).pack(side="left")

root.mainloop()