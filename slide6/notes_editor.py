import tkinter as tk

root = tk.Tk()
root.title("Notes Editor")
root.geometry("560x360")
root.minsize(410, 240)

header = tk.Frame(root)
header.pack(fill="x")
tk.Label(header, text="Notes Editor", font=("Arial", 17, "bold")).pack(pady=10)

actions = tk.Frame(root)
actions.pack(fill="x", padx=12, pady=(0, 6))

editor = tk.Text(root, wrap="word", font=("Arial", 11))
editor.pack(fill="both", expand=True, padx=12, pady=(0, 8))

status = tk.StringVar(value="Editor enabled.")
tk.Label(root, textvariable=status).pack(anchor="w", padx=12, pady=(0, 8))


def clear_notes():
    editor.delete("1.0", tk.END)
    status.set("Notes cleared.")


def insert_sample():
    editor.insert(tk.INSERT, "Advanced Programming\nToday we practised Tkinter.\n")
    status.set("Sample text inserted.")


def toggle_editor():
    if editor.cget("state") == tk.NORMAL:
        editor.configure(state=tk.DISABLED)
        clear_button.configure(state=tk.DISABLED)
        sample_button.configure(state=tk.DISABLED)
        toggle_button.configure(text="Enable")
        status.set("Editor disabled.")
    else:
        editor.configure(state=tk.NORMAL)
        clear_button.configure(state=tk.NORMAL)
        sample_button.configure(state=tk.NORMAL)
        toggle_button.configure(text="Disable")
        status.set("Editor enabled.")


clear_button = tk.Button(actions, text="Clear", command=clear_notes)
sample_button = tk.Button(actions, text="Insert Sample Text", command=insert_sample)
toggle_button = tk.Button(actions, text="Disable", command=toggle_editor)

for button in (clear_button, sample_button, toggle_button):
    button.pack(side="left", padx=(0, 6))

editor.focus_set()
root.mainloop()