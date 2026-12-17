def read_students():
    try:
        with open("students.txt", "r", encoding="utf-8") as file:
            return [
                line.strip().split("|", 1)
                for line in file
                if line.strip()
            ]
    except FileNotFoundError:
        print("students.txt was not found.")
        return []


initial_students = [
    ("101", "Ahmad"),
    ("102", "Sara"),
    ("103", "Ali"),
    ("104", "Maryam"),
    ("105", "Fatima"),
]


try:
    with open("students.txt", "x", encoding="utf-8") as file:
        for student_id, name in initial_students:
            file.write(f"{student_id}|{name}\n")
except FileExistsError:
    pass

students = read_students()

print("All students:")
for student_id, name in students:
    print(student_id, name)

search_id = "103"
for student_id, name in students:
    if student_id == search_id:
        print("Found:", student_id, name)
        break
else:
    print("Student not found.")

new_id = "106"
if new_id not in {student_id for student_id, _ in students}:
    with open("students.txt", "a", encoding="utf-8") as file:
        file.write(f"{new_id}|Omar\n")
    print("New student added.")

print("Total records:", len(read_students()))