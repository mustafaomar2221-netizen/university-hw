from math import isfinite


class InvalidOperationError(Exception):
    pass


def calculate(first: float, second: float, operator: str) -> float:
    if operator == "+":
        return first + second
    if operator == "-":
        return first - second
    if operator == "*":
        return first * second
    if operator == "/":
        return first / second

    raise InvalidOperationError("Choose +, -, * or /.")


while True:
    try:
        first = float(input("First number: "))
        second = float(input("Second number: "))

        if not isfinite(first) or not isfinite(second):
            raise ValueError("Numbers must be finite.")

        operator = input("Operation (+, -, *, /): ").strip()
        result = calculate(first, second, operator)

    except ValueError:
        print("Please enter two valid numbers.")
    except ZeroDivisionError:
        print("You cannot divide by zero.")
    except InvalidOperationError as error:
        print(error)
    else:
        print("Result:", result)
    finally:
        print("Calculation attempt completed.")

    if input("Try again? (y/n): ").strip().lower() != "y":
        break