import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Settings Panel")
root.geometry("460x400")
root.columnconfigure(0, weight=1)

panel = ttk.Frame(root, padding=12)
panel.grid(row=0, column=0, sticky="ew")

notifications = {
    "Email": tk.BooleanVar(value=True),
    "SMS": tk.BooleanVar(value=False),
    "Desktop": tk.BooleanVar(value=False),
}
theme = tk.StringVar(value="System")
volume = tk.IntVar(value=50)
language = tk.StringVar(value="English")
summary = tk.StringVar()

notification_box = ttk.LabelFrame(panel, text="Notifications", padding=8)
notification_box.pack(fill="x", pady=4)

for name, variable in notifications.items():
    ttk.Checkbutton(notification_box, text=name, variable=variable).pack(
        side="left", padx=5
    )

theme_box = ttk.LabelFrame(panel, text="Theme", padding=8)
theme_box.pack(fill="x", pady=4)

for option in ("Light", "Dark", "System"):
    ttk.Radiobutton(theme_box, text=option, value=option, variable=theme).pack(
        side="left", padx=5
    )

tk.Scale(
    panel, label="Notification volume", from_=0, to=100,
    orient="horizontal", variable=volume,
).pack(fill="x", pady=4)

ttk.Label(panel, text="Language").pack(anchor="w")
ttk.Combobox(
    panel, textvariable=language,
    values=("English", "Dari", "Pashto"), state="readonly",
).pack(fill="x", pady=(0, 8))


def show_settings():
    selected = [name for name, variable in notifications.items() if variable.get()]
    summary.set(
        f"Notifications: {', '.join(selected) or 'None'}\n"
        f"Theme: {theme.get()} | Volume: {volume.get()}%"
        f" | Language: {language.get()}"
    )


def save_settings():
    show_settings()
    summary.set("Settings saved for this session.\n" + summary.get())


def reset_settings():
    for name, variable in notifications.items():
        variable.set(name == "Email")
    theme.set("System")
    volume.set(50)
    language.set("English")
    show_settings()


actions = ttk.Frame(panel)
actions.pack(fill="x", pady=4)
ttk.Button(actions, text="Save", command=save_settings).pack(side="left", padx=(0, 6))
ttk.Button(actions, text="Reset", command=reset_settings).pack(side="left")
ttk.Label(panel, textvariable=summary, wraplength=420).pack(anchor="w", pady=6)

show_settings()
root.mainloop()