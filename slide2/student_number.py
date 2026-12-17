# تمرین ۱ — نمره‌های دانشجویان

scores = [85, 92, 58, 74, 60, 92, 47, 71, 85, 66]
ids = [101, 102, 103, 104, 105, 106, 107, 108, 109, 110]
names = ["Ahmad", "Sara", "Ali", "Maryam", "Omar",
         "Mina", "Bilal", "Fatima", "Hassan", "Zahra"]

print("Minimum:", min(scores))
print("Maximum:", max(scores))
print("Average:", sum(scores) / len(scores))

passed = [score for score in scores if score >= 60]
print("Passed:", passed)

unique_scores = set(scores)
# نمره‌های 85 و 92 در لیست تکرار شده‌اند، اما در مجموعه یک بار می‌آیند.
print("Unique scores:", sorted(unique_scores))

students = dict(zip(ids, names))
print("Student 104:", students.get(104, "Student not found"))

records = list(zip(ids, names, scores))
records.sort(key=lambda student: student[2], reverse=True)

for rank, (student_id, name, score) in enumerate(records, start=1):
    print(rank, student_id, name, score)