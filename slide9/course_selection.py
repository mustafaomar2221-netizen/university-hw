import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Course Selection")
root.geometry("480x390")
root.minsize(360, 320)
root.columnconfigure(0, weight=1)
root.rowconfigure(1, weight=1)

courses = (
    "Python Programming", "Database Systems", "Computer Networks", "Web Design",
    "Operating Systems", "Software Engineering", "Data Structures", "Algorithms",
    "Computer Graphics", "Statistics", "Discrete Mathematics", "Information Systems",
)

semester = tk.StringVar(value="Semester 1")
count = tk.StringVar(value="Selected courses: 0")
summary = tk.StringVar()

semester_frame = ttk.Frame(root)
semester_frame.grid(row=0, column=0, sticky="ew", padx=12, pady=8)
ttk.Label(semester_frame, text="Semester").pack(side="left", padx=(0, 8))
ttk.Combobox(
    semester_frame, textvariable=semester, state="readonly",
    values=[f"Semester {number}" for number in range(1, 9)],
).pack(side="left")

course_frame = ttk.Frame(root)
course_frame.grid(row=1, column=0, sticky="nsew", padx=12)
course_frame.columnconfigure(0, weight=1)
course_frame.rowconfigure(0, weight=1)

course_list = tk.Listbox(
    course_frame, selectmode=tk.EXTENDED, exportselection=False, height=6
)
scrollbar = ttk.Scrollbar(course_frame, orient="vertical", command=course_list.yview)
course_list.configure(yscrollcommand=scrollbar.set)
course_list.grid(row=0, column=0, sticky="nsew")
scrollbar.grid(row=0, column=1, sticky="ns")
course_list.insert(tk.END, *courses)


def update_count(event=None):
    count.set(f"Selected courses: {len(course_list.curselection())}")


def show_selection():
    selected = [course_list.get(index) for index in course_list.curselection()]
    summary.set(f"{semester.get()}\nCourses: {', '.join(selected) or 'None selected'}")


def clear_selection():
    course_list.selection_clear(0, tk.END)
    update_count()
    summary.set("Selection cleared.")


course_list.bind("<<ListboxSelect>>", update_count)

actions = ttk.Frame(root)
actions.grid(row=2, column=0, sticky="ew", padx=12, pady=8)
ttk.Button(actions, text="Show Selection", command=show_selection).pack(side="left")
ttk.Button(actions, text="Clear Selection", command=clear_selection).pack(
    side="left", padx=6
)

ttk.Label(root, textvariable=count).grid(row=3, column=0, sticky="w", padx=12)
ttk.Label(root, textvariable=summary, wraplength=330).grid(
    row=4, column=0, sticky="w", padx=12, pady=8
)

root.mainloop()