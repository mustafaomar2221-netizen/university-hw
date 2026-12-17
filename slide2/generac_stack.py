# تمرین ۳ — Generic Stack

from typing import Generic, TypeVar


T = TypeVar("T")


# Generic[T] اجازه می‌دهد یک کلاس را برای نوع‌های مختلف استفاده کنیم.
# مثلاً در Stack[int]، نوع ورودی push و نوع خروجی pop هر دو int هستند.
class Stack(Generic[T]):
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._items.pop()

    def peek(self) -> T:
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._items[-1]

    def is_empty(self) -> bool:
        return not self._items

    def size(self) -> int:
        return len(self._items)


numbers = Stack[int]()
numbers.push(10)
numbers.push(20)

print("Top number:", numbers.peek())
print("Size after peek:", numbers.size())
print("Removed number:", numbers.pop())

names = Stack[str]()
names.push("Ahmad")
names.push("Sara")

print("Top name:", names.peek())
print("Removed name:", names.pop())

empty_stack = Stack[int]()
print("Is empty:", empty_stack.is_empty())

try:
    empty_stack.pop()
except IndexError as error:
    print(error)