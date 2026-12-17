import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Student Preferences")
root.geometry("510x540")
root.minsize(390, 460)
root.columnconfigure(0, weight=1)
root.rowconfigure(2, weight=1)

department = tk.StringVar()
study_mode = tk.StringVar()
experience = tk.IntVar(value=0)
summary = tk.StringVar()

profile = ttk.LabelFrame(root, text="Student", padding=8)
profile.grid(row=0, column=0, sticky="ew", padx=12, pady=6)
profile.columnconfigure(1, weight=1)

ttk.Label(profile, text="Name").grid(row=0, column=0, sticky="w", padx=(0, 8))
name_entry = ttk.Entry(profile)
name_entry.grid(row=0, column=1, sticky="ew", pady=3)

ttk.Label(profile, text="Department").grid(row=1, column=0, sticky="w", padx=(0, 8))
ttk.Combobox(
    profile, textvariable=department, state="readonly",
    values=("Information Systems", "Software Engineering", "Computer Science"),
).grid(row=1, column=1, sticky="ew", pady=3)

preferences = ttk.LabelFrame(root, text="Study and Communication", padding=8)
preferences.grid(row=1, column=0, sticky="ew", padx=12, pady=6)

for index, option in enumerate(("On Campus", "Online", "Hybrid")):
    ttk.Radiobutton(
        preferences, text=option, value=option, variable=study_mode
    ).grid(row=0, column=index, sticky="w", padx=4)

communication = {method: tk.BooleanVar() for method in ("Email", "SMS", "Phone")}
for index, (method, variable) in enumerate(communication.items()):
    ttk.Checkbutton(preferences, text=method, variable=variable).grid(
        row=1, column=index, sticky="w", padx=4
    )

skills_box = ttk.LabelFrame(root, text="Programming Skills", padding=8)
skills_box.grid(row=2, column=0, sticky="nsew", padx=12, pady=6)
skills_box.columnconfigure(0, weight=1)
skills_box.rowconfigure(1, weight=1)

tk.Scale(
    skills_box, label="Experience level", from_=0, to=10,
    orient="horizontal", variable=experience,
).grid(row=0, column=0, sticky="ew")

skills_list = tk.Listbox(skills_box, height=5, selectmode=tk.MULTIPLE, exportselection=False)
skills_list.grid(row=1, column=0, sticky="nsew")
skills_list.insert(tk.END, "Python", "SQL", "HTML", "CSS", "JavaScript")


def show_preferences():
    name = name_entry.get().strip()
    skills = [skills_list.get(index) for index in skills_list.curselection()]

    if not name or not department.get() or not study_mode.get() or not skills:
        summary.set("Enter a name and select a department, study mode and skill.")
        return

    methods = [method for method, variable in communication.items() if variable.get()]
    summary.set(
        f"Name: {name}\nDepartment: {department.get()}\n"
        f"Study mode: {study_mode.get()}\nCommunication: {', '.join(methods) or 'None'}\n"
        f"Experience: {experience.get()}/10\nSkills: {', '.join(skills)}"
    )


ttk.Button(root, text="Show Preferences", command=show_preferences).grid(
    row=3, column=0, sticky="w", padx=12, pady=4
)
ttk.Label(root, textvariable=summary, wraplength=360).grid(
    row=4, column=0, sticky="w", padx=12, pady=6
)

name_entry.focus_set()
root.mainloop()