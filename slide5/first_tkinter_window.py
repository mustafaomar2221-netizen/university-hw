import tkinter as tk

window = tk.Tk()
window.title("Advanced ProgrammingLab")
window.geometry("440x250")
window.minsize(330, 220)

heading = tk.Label(
    window,
    text="Advanced Programming Lab",
    font=("Arial", 16, "bold"),
    bg="#dceafa",
    pady=12,
)
heading.pack(fill="x", padx=12, pady=(12, 8))

status = tk.StringVar(value="Select a button.")

buttons = tk.Frame(window)
buttons.pack(padx=12, pady=8)

tk.Button(
    buttons, text="Welcome", command=lambda: status.set("Welcome to the lab!")
).pack(side="left", padx=5)

tk.Button(
    buttons, text="About", command=lambda: status.set("This is a Tkinter window.")
).pack(side="left", padx=5)

tk.Button(
    buttons, text="Reset", command=lambda: status.set("Select a button.")
).pack(side="left", padx=5)

tk.Label(window, textvariable=status).pack(padx=12, pady=10)

# دکمهٔ × ویندوز برنامه را به‌صورت عادی می‌بندد.
window.mainloop()