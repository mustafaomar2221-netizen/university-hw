import csv


students = [
    [101, "Ahmad Rahimi", 75, 89],
    [102, "Sara, Ahmadi", 60, 70],
    [103, 'Ali "Reza" Karimi', 48, 56],
    [104, "Maryam Noori", 64, 56],
    [105, "Fatima Sadat", 90, 95],
]

columns = ["student_id", "name", "midterm", "final"]

with open("gradebook.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(columns)
    writer.writerows(students)

pass_mark = 60
results = []


with open("gradebook.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    print(f"Passed students (average >= {pass_mark}):")
    for student in reader:
        midterm = int(student["midterm"])
        final = int(student["final"])
        total = midterm + final
        average = total / 2

        passed = average >= pass_mark
        if passed:
            print(f"{student['name']} | Total: {total} | Average: {average:.2f}")

        student["total"] = total
        student["average"] = f"{average:.2f}"
        student["status"] = "Pass" if passed else "Fail"
        results.append(student)

result_columns = columns + ["total", "average", "status"]

with open("results.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=result_columns)
    writer.writeheader()
    writer.writerows(results)