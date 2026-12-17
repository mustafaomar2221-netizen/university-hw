# تمرین ۲ — ثبت‌نام درس‌ها

from typing import TypedDict


class Student(TypedDict):
    name: str
    courses: set[str]


students: dict[int, Student] = {
    101: {"name": "Ahmad", "courses": {"CS201", "CS202"}},
    102: {"name": "Sara", "courses": {"CS202", "CS203"}},
    103: {"name": "Ali", "courses": {"CS204"}},
}

ahmad_courses: set[str] = students[101]["courses"]
sara_courses: set[str] = students[102]["courses"]

ahmad_courses.add("CS205")
ahmad_courses.add("CS205")
sara_courses.discard("CS203")

common_courses: set[str] = ahmad_courses & sara_courses

all_courses: set[str] = set()
for student in students.values():
    all_courses = all_courses | student["courses"]

print("Ahmad's courses:", sorted(ahmad_courses))
print("Sara's courses:", sorted(sara_courses))
print("Common courses:", sorted(common_courses))
print("All courses:", sorted(all_courses))