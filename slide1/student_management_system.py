import re
from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, name, email):
        self.name = name
        self.email = email

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if not isinstance(value, str):
            raise TypeError("Email must be a string.")

        value = value.strip()
        if not re.fullmatch(r"[^@\s]+@[^@\s.]+(?:\.[^@\s.]+)+", value):
            raise ValueError("Invalid email address.")

        self._email = value

    @abstractmethod
    def role_info(self):
        """Return information about the person's role."""

    def __str__(self):
        return f"{self.name} ({self.email})"


class Student(Person):
    def __init__(self, name, email, student_id):
        super().__init__(name, email)
        self.student_id = student_id

    def role_info(self):
        return f"Student ID: {self.student_id}"


class Lecturer(Person):
    def __init__(self, name, email, department):
        super().__init__(name, email)
        self.department = department

    def role_info(self):
        return f"Lecturer in {self.department}"


class Course:
    def __init__(self, title, lecturer):
        self.title = title
        self.lecturer = lecturer
        self.students = []

    def enroll(self, student):
        if not isinstance(student, Student):
            raise TypeError("Only Student objects can be enrolled.")

        self.students.append(student)

    def __str__(self):
        return (
            f"{self.title} | Lecturer: {self.lecturer.name} | "
            f"Students: {len(self.students)}"
        )


if __name__ == "__main__":
    ali = Student("Ali", "ali@example.com", "S101")
    maryam = Student("Maryam", "maryam@example.com", "S102")
    lecturer = Lecturer("Ahmad", "ahmad@example.com", "Information Systems")

    course = Course("Advanced Programming", lecturer)
    course.enroll(ali)
    course.enroll(maryam)

    people = [ali, maryam, lecturer]

    print("People")
    for person in people:
        print(f"{person} | {person.role_info()}")

    print("\nCourse")
    print(course)

    print("\nEnrolled students")
    for student in course.students:
        print(student)