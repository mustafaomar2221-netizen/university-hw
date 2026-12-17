import tkinter as tk

window = tk.Tk()
window.title("Responsive Layout")
window.geometry("460x240")
window.minsize(300, 180)

header = tk.Frame(window, bg="#dceafa")
header.pack(fill="x")

content = tk.Frame(window)
content.pack(fill="both", expand=True, padx=16, pady=12)

footer = tk.Frame(window, bg="#eeeeee")
footer.pack(fill="x")

tk.Label(
    header, text="Student Profile", font=("Arial", 16, "bold"), bg="#dceafa"
).pack(pady=10)

content.columnconfigure(1, weight=1)

tk.Label(content, text="Name").grid(
    row=0, column=0, sticky="w", padx=(0, 10), pady=6
)
name_entry = tk.Entry(content)
name_entry.grid(row=0, column=1, sticky="ew", pady=6)

tk.Label(content, text="Email").grid(
    row=1, column=0, sticky="w", padx=(0, 10), pady=6
)
email_entry = tk.Entry(content)
email_entry.grid(row=1, column=1, sticky="ew", pady=6)

tk.Label(
    footer,
    text="Resize the window to see the fields expand.",
    bg="#eeeeee",
).pack(padx=8, pady=8)

# pack سه Frame را داخل window می‌چیند.
# grid ویجت‌های داخل content را می‌چیند. هر مدیر چیدمان والد جدا دارد.
# weight=1 فضای اضافی را به ستون دوم می‌دهد و sticky="ew" عرض Entry را زیاد می‌کند.
window.mainloop()