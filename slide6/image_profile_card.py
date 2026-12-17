from pathlib import Path
import tkinter as tk
from tkinter import simpledialog

root = tk.Tk()
root.title("Profile Card")
root.geometry("380x320")

card = tk.Frame(root, bg="#eef4fb", padx=20, pady=16)
card.pack(fill="both", expand=True, padx=12, pady=12)

image_path = Path("profile.png")

if image_path.is_file():
    profile_image = tk.PhotoImage(file=str(image_path))
else:
    # تصویر نمونه به‌صورت PNG در حافظه ساخته می‌شود.
    placeholder = tk.PhotoImage(width=80, height=80)
    placeholder.put("#dceafa", to=(0, 0, 80, 80))
    placeholder.put("#527da8", to=(28, 13, 52, 37))
    placeholder.put("#527da8", to=(18, 44, 62, 67))
    png_data = root.tk.call(str(placeholder), "data", "-format", "png")
    profile_image = tk.PhotoImage(data=png_data, format="png")

photo_label = tk.Label(card, image=profile_image, bg="#eef4fb")
photo_label.image = profile_image  # مرجع تصویر را زنده نگه می‌دارد.
photo_label.pack(pady=(0, 8))

full_name = tk.StringVar(value="Ahmad Rahimi")

tk.Label(
    card, textvariable=full_name, bg="#eef4fb", font=("Arial", 16, "bold")
).pack()
tk.Label(card, text="Information Systems", bg="#eef4fb").pack(pady=3)
tk.Label(card, text="ahmad@example.com", bg="#eef4fb").pack()

actions = tk.Frame(card, bg="#eef4fb")
actions.pack(pady=12)


def edit_name():
    new_name = simpledialog.askstring(
        "Edit Profile", "Full name:", initialvalue=full_name.get(), parent=root
    )
    if new_name and new_name.strip():
        full_name.set(new_name.strip())


edit_icon = profile_image.subsample(
    max(1, (profile_image.width() + 15) // 16),
    max(1, (profile_image.height() + 15) // 16),
)

# compound="left" تصویر را سمت چپ متن دکمه نشان می‌دهد.
edit_button = tk.Button(
    actions, text="Edit", image=edit_icon, compound="left", command=edit_name
)
edit_button.image = edit_icon
edit_button.pack(side="left", padx=4)
tk.Button(actions, text="Close", command=root.destroy).pack(side="left", padx=4)

root.mainloop()