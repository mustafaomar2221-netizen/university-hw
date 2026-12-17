import tkinter as tk

root = tk.Tk()
root.title("Keyboard Event Viewer")
root.geometry("500x270")

last_key = tk.StringVar(value="Last key: —")
status = tk.StringVar(value="Click the Entry or the empty area, then press a key.")

tk.Label(root, text="Keyboard Event Viewer", font=("Arial", 16, "bold")).pack(pady=10)

entry = tk.Entry(root, width=35)
entry.pack(pady=5)

focus_area = tk.Frame(root, bg="#dceafa", height=40)
focus_area.pack(fill="x", padx=18, pady=5)

tk.Label(root, textvariable=last_key).pack(pady=8)
tk.Label(root, textvariable=status, wraplength=455).pack(pady=5)


def focus_window(event):
    root.focus_set()


def show_key(event):
    last_key.set(f"keysym = {event.keysym!r} | char = {event.char!r}")

    if event.widget is entry:
        status.set("Entry has focus. Printable keys also appear in the Entry.")
    else:
        status.set("Window has focus. The key appears only in the label.")


def clear_display(event):
    last_key.set("Last key: —")
    status.set("Display cleared.")
    return "break"


def save_shortcut(event):
    status.set("Saved")
    return "break"


focus_area.bind("<Button-1>", focus_window)
root.bind("<KeyPress>", show_key)
root.bind("<Escape>", clear_display)
root.bind("<Control-s>", save_shortcut)

entry.focus_set()
root.mainloop()