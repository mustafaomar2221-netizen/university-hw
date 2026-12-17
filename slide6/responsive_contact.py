from pathlib import Path
import tkinter as tk

root = tk.Tk()
root.title("Contact Form")
root.geometry("500x390")
root.minsize(390, 320)

header = tk.Frame(root, bg="#dceafa")
header.pack(fill="x")

logo_path = Path("logo.png")
if logo_path.is_file():
    original_logo = tk.PhotoImage(file=str(logo_path))
    scale = max(1, (max(original_logo.width(), original_logo.height()) + 31) // 32)
    logo = original_logo.subsample(scale)
    logo_label = tk.Label(header, image=logo, bg="#dceafa")
    logo_label.image = logo
    logo_label.pack(side="left", padx=(12, 0))

tk.Label(
    header, text="Contact Form", bg="#dceafa", font=("Arial", 17, "bold")
).pack(side="left", padx=12, pady=10)

content = tk.Frame(root)
content.pack(fill="both", expand=True, padx=14, pady=10)
content.columnconfigure(1, weight=1)
content.rowconfigure(3, weight=1)

entries = {}

for row, field in enumerate(("Name", "Email", "Subject")):
    tk.Label(content, text=field).grid(
        row=row, column=0, sticky="w", padx=(0, 10), pady=4
    )
    entry = tk.Entry(content)
    entry.grid(row=row, column=1, sticky="ew", pady=4)
    entries[field] = entry

tk.Label(content, text="Message").grid(row=3, column=0, sticky="nw", pady=4)
message = tk.Text(content, width=26, height=5, wrap="word")
message.grid(row=3, column=1, sticky="nsew", pady=4)

actions = tk.Frame(root)
actions.pack(fill="x", padx=14)
status = tk.StringVar(value="Fill in the form, then click Check.")
tk.Label(root, textvariable=status).pack(anchor="w", padx=14, pady=8)


def read_form():
    data = {field: entry.get().strip() for field, entry in entries.items()}
    data["Message"] = message.get("1.0", "end-1c").strip()
    return data


def validation_error(data):
    for field, value in data.items():
        if not value:
            return f"{field} is required."

    email = data["Email"]
    local, separator, domain = email.partition("@")
    if (
        not local or not separator or "@" in domain
        or "." not in domain.strip(".") or any(char.isspace() for char in email)
    ):
        return "Enter a valid email address."

    return ""


def check_form():
    error = validation_error(read_form())
    send_button.configure(state=tk.DISABLED if error else tk.NORMAL)
    status.set(error or "The form is ready to send.")


def clear_form():
    for entry in entries.values():
        entry.delete(0, tk.END)

    message.delete("1.0", tk.END)
    send_button.configure(state=tk.DISABLED)
    entries["Name"].focus_set()
    status.set("Form cleared.")


def send_form():
    data = read_form()
    error = validation_error(data)

    if error:
        send_button.configure(state=tk.DISABLED)
        status.set(error)
        return

    print(data)  # شبیه‌سازی ارسال با چاپ پیام در کنسول.
    clear_form()
    status.set("Message printed to the console.")


tk.Button(actions, text="Check", command=check_form).pack(side="left", padx=(0, 6))
send_button = tk.Button(actions, text="Send", state=tk.DISABLED, command=send_form)
send_button.pack(side="left", padx=(0, 6))
tk.Button(actions, text="Clear", command=clear_form).pack(side="left")

root.mainloop()
