# تمرین ۴ — Student Course Registration Manager

from typing import TypedDict, TypeVar


class Student(TypedDict):
    name: str
    courses: set[str]


# دیکشنری برای پیدا کردن دانشجو با شناسه است.
# مجموعه برای نگهداری کد درس‌های یکتا است.
# لیست برای نمایش مرتب استفاده می‌شود.
# تاپل شناسه و رکورد هر دانشجو را کنار هم نگه می‌دارد.
Registry = dict[int, Student]
T = TypeVar("T")


def search(records: dict[int, T], record_id: int) -> T | None:
    return records.get(record_id)


def add_student(students: Registry, student_id: int, name: str) -> None:
    if student_id in students:
        raise ValueError("Student ID already exists.")

    name = name.strip()
    if not name:
        raise ValueError("Student name cannot be empty.")

    students[student_id] = {"name": name, "courses": set()}


def register_course(students: Registry, student_id: int, course: str) -> None:
    student = search(students, student_id)
    if student is None:
        raise ValueError("Student not found.")

    course = course.strip().upper()
    if not course:
        raise ValueError("Course code cannot be empty.")

    student["courses"].add(course)


def drop_course(students: Registry, student_id: int, course: str) -> None:
    student = search(students, student_id)
    if student is None:
        raise ValueError("Student not found.")

    student["courses"].discard(course.strip().upper())


def unique_courses(students: Registry) -> set[str]:
    return {
        course
        for student in students.values()
        for course in student["courses"]
    }


def students_by_name(students: Registry) -> list[tuple[int, Student]]:
    return sorted(students.items(), key=lambda row: row[1]["name"].casefold())


def students_in_course(students: Registry, course: str) -> list[str]:
    course = course.strip().upper()
    return [
        student["name"]
        for _, student in students_by_name(students)
        if course in student["courses"]
    ]


def main() -> None:
    students: Registry = {}

    add_student(students, 103, "Sara")
    add_student(students, 101, "Ahmad")
    add_student(students, 102, "Maryam")

    register_course(students, 101, "CS201")
    register_course(students, 101, "CS201")
    register_course(students, 102, "CS202")
    register_course(students, 103, "CS201")
    register_course(students, 103, "CS202")
    drop_course(students, 103, "CS202")

    found = search(students, 102)
    if found is not None:
        print("Student 102:", found["name"])

    print("Students:")
    for student_id, student in students_by_name(students):
        courses = ", ".join(sorted(student["courses"]))
        print(f"{student_id} | {student['name']} | {courses or 'No courses'}")

    print("Unique courses:", sorted(unique_courses(students)))
    print("Students in CS201:", students_in_course(students, "CS201"))


if __name__ == "__main__":
    main()


# نمونهٔ خروجی
# Student 102: Maryam
# Students:
# 101 | Ahmad | CS201
# 102 | Maryam | CS202
# 103 | Sara | CS201
# Unique courses: ['CS201', 'CS202']
# Students in CS201: ['Ahmad', 'Sara']