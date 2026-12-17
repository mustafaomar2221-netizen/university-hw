import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Dynamic Preferences")
root.geometry("410x280")
root.columnconfigure(0, weight=1)

enabled = tk.BooleanVar(value=False)
frequency = tk.StringVar(value="Daily")
volume = tk.IntVar(value=50)
status = tk.StringVar()

panel = ttk.Frame(root, padding=12)
panel.grid(row=0, column=0, sticky="ew")
panel.columnconfigure(1, weight=1)


def refresh_status(*args):
    state = "Enabled" if enabled.get() else "Disabled"
    status.set(
        f"Notifications: {state}\nFrequency: {frequency.get()}"
        f" | Volume: {volume.get()}%"
    )


def update_controls():
    if enabled.get():
        frequency_box.configure(state="readonly")
        volume_scale.configure(state=tk.NORMAL)
    else:
        frequency_box.configure(state=tk.DISABLED)
        volume_scale.configure(state=tk.DISABLED)

    refresh_status()


def reset_settings():
    enabled.set(False)
    frequency.set("Daily")
    volume.set(50)
    update_controls()


ttk.Checkbutton(
    panel, text="Enable Notifications", variable=enabled, command=update_controls
).grid(row=0, column=0, columnspan=2, sticky="w", pady=5)

ttk.Label(panel, text="Frequency").grid(row=1, column=0, sticky="w", padx=(0, 8))
frequency_box = ttk.Combobox(
    panel, textvariable=frequency, values=("Immediately", "Daily", "Weekly")
)
frequency_box.grid(row=1, column=1, sticky="ew", pady=4)

volume_scale = tk.Scale(
    panel, label="Volume", from_=0, to=100, orient="horizontal", variable=volume
)
volume_scale.grid(row=2, column=0, columnspan=2, sticky="ew", pady=4)

ttk.Button(panel, text="Reset", command=reset_settings).grid(
    row=3, column=0, sticky="w", pady=5
)
ttk.Label(panel, textvariable=status).grid(
    row=4, column=0, columnspan=2, sticky="w", pady=5
)

frequency.trace_add("write", refresh_status)
volume.trace_add("write", refresh_status)

update_controls()
root.mainloop()