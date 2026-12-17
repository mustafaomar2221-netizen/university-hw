import tkinter as tk

window = tk.Tk()
window.title("Calculator Layout")
window.geometry("320x340")
window.minsize(240, 260)

display = tk.Entry(window, font=("Arial", 22), justify="right")
display.grid(
    row=0, column=0, columnspan=4, sticky="ew", padx=8, pady=(10, 6)
)

keys = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", "=", "+"],
]

for column in range(4):
    window.columnconfigure(column, weight=1, uniform="keypad")

for row, key_row in enumerate(keys, start=1):
    window.rowconfigure(row, weight=1)

    for column, key in enumerate(key_row):
        tk.Button(window, text=key, font=("Arial", 15)).grid(
            row=row, column=column, sticky="nsew", padx=4, pady=4
        )

window.mainloop()