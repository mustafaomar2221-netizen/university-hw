from abc import ABC, abstractmethod
from dataclasses import dataclass, replace
from datetime import date, timedelta


def required_text(value: str, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be non-empty text.")
    return value.strip()


class Person(ABC):
    def __init__(self, name: str):
        self.name = name

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        self._name = required_text(value, "Name")

    @abstractmethod
    def role_info(self) -> str:
        """Describe the person's role."""

    def __str__(self) -> str:
        return f"{self.name} ({self.role_info()})"


class Member(Person):
    def __init__(self, member_id: str, name: str):
        super().__init__(name)
        self._member_id = required_text(member_id, "Member ID")

    @property
    def member_id(self) -> str:
        return self._member_id

    def role_info(self) -> str:
        return f"Member {self.member_id}"


class Librarian(Person):
    def __init__(self, staff_id: str, name: str):
        super().__init__(name)
        self._staff_id = required_text(staff_id, "Staff ID")

    @property
    def staff_id(self) -> str:
        return self._staff_id

    def role_info(self) -> str:
        return f"Librarian {self.staff_id}"


@dataclass(frozen=True)
class Book:
    copy_id: str
    title: str
    author: str

    def __post_init__(self) -> None:
        for attr in ("copy_id", "title", "author"):
            value = required_text(getattr(self, attr), attr)
            object.__setattr__(self, attr, value)

    def __str__(self) -> str:
        return f"{self.title} by {self.author} [{self.copy_id}]"


@dataclass(frozen=True)
class Loan:
    book: Book
    member: Member
    borrowed_on: date
    due_on: date
    returned_on: date | None = None

    def __post_init__(self) -> None:
        if self.due_on < self.borrowed_on:
            raise ValueError("The due date cannot precede borrowing.")
        if self.returned_on is not None and self.returned_on < self.borrowed_on:
            raise ValueError("The return date cannot precede borrowing.")

    @property
    def is_active(self) -> bool:
        return self.returned_on is None

    def __str__(self) -> str:
        if self.is_active:
            status = f"due {self.due_on}"
        else:
            status = f"returned {self.returned_on}"

        return f"{self.book.copy_id} / {self.member.member_id} | {status}"


class Library:
    LOAN_DAYS = 14

    def __init__(self, name: str):
        self.name = required_text(name, "Library name")
        self._books: dict[str, Book] = {}
        self._members: dict[str, Member] = {}
        self._loans: list[Loan] = []

    @property
    def books(self) -> tuple[Book, ...]:
        return tuple(self._books.values())

    @property
    def members(self) -> tuple[Member, ...]:
        return tuple(self._members.values())

    @property
    def loans(self) -> tuple[Loan, ...]:
        return tuple(self._loans)

    def add_book(self, copy_id: str, title: str, author: str) -> Book:
        book = Book(copy_id, title, author)
        if book.copy_id in self._books:
            raise ValueError(f"Duplicate copy ID: {book.copy_id}")

        self._books[book.copy_id] = book
        return book

    def register_member(self, member_id: str, name: str) -> Member:
        member = Member(member_id, name)
        if member.member_id in self._members:
            raise ValueError(f"Duplicate member ID: {member.member_id}")

        self._members[member.member_id] = member
        return member

    def _get_book(self, copy_id: str) -> Book:
        copy_id = required_text(copy_id, "Copy ID")
        if copy_id not in self._books:
            raise ValueError(f"Unknown copy ID: {copy_id}")
        return self._books[copy_id]

    def _active_loan_index(self, copy_id: str) -> int | None:
        for index, loan in enumerate(self._loans):
            if loan.book.copy_id == copy_id and loan.is_active:
                return index
        return None

    def borrow(self, copy_id: str, member_id: str, on: date) -> Loan:
        book = self._get_book(copy_id)
        member_id = required_text(member_id, "Member ID")

        if member_id not in self._members:
            raise ValueError(f"Unknown member ID: {member_id}")
        if self._active_loan_index(book.copy_id) is not None:
            raise ValueError(f"Copy is already on loan: {book.copy_id}")

        for previous in reversed(self._loans):
            if previous.book == book:
                if previous.returned_on is not None and on < previous.returned_on:
                    raise ValueError("Borrowing cannot precede the previous return.")
                break

        due_on = on + timedelta(days=self.LOAN_DAYS)
        loan = Loan(book, self._members[member_id], on, due_on)
        self._loans.append(loan)
        return loan

    def return_book(self, copy_id: str, on: date) -> Loan:
        book = self._get_book(copy_id)
        index = self._active_loan_index(book.copy_id)
        if index is None:
            raise ValueError(f"Copy is not on loan: {book.copy_id}")

        returned_loan = replace(self._loans[index], returned_on=on)
        self._loans[index] = returned_loan
        return returned_loan

    def __str__(self) -> str:
        active = sum(loan.is_active for loan in self._loans)
        return (
            f"{self.name} | Copies: {len(self._books)} | "
            f"Members: {len(self._members)} | Active loans: {active}"
        )


def main() -> None:
    library = Library("Kabul Learning Library")
    book = library.add_book("B001", "Think Python", "Allen B. Downey")
    member = library.register_member("M001", "Ali")
    librarian = Librarian("L001", "Maryam")

    people: list[Person] = [member, librarian]
    for person in people:
        print(person)

    print(book)
    print(library.borrow(book.copy_id, member.member_id, date(2026, 11, 29)))
    print(library)
    print(library.return_book(book.copy_id, date(2026, 12, 4)))
    print(library)


if __name__ == "__main__":
    main()