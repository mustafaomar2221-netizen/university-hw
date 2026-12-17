class InvalidGradeError(Exception):
    pass


def validate_grade(value: str | int | float) -> float:
    try:
        grade = float(value)
    except (ValueError, TypeError, OverflowError) as error:
        raise InvalidGradeError("Enter a valid numeric grade.") from error

    if not 0 <= grade <= 100:
        raise InvalidGradeError("The grade must be between 0 and 100.")

    return grade

test_values = ["85.5", "hello", "-5", "120", "0", "100"]

for value in test_values:
    try:
        grade = validate_grade(value)
    except InvalidGradeError as error:
        print(f"{value!r}: {error}")
    else:
        print(f"{value!r}: Accepted grade {grade:g}")