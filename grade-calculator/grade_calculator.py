"""Simple multi-subject grade calculator."""

GRADE_CRITERIA = [
    (90, "A+"),
    (80, "A"),
    (70, "B"),
    (60, "C"),
    (50, "D"),
    (0, "F"),
]


def validate_marks(marks, max_marks=100):
    """Validate one mark value."""
    if not isinstance(marks, (int, float)):
        raise ValueError("Marks must be a number.")
    if marks < 0 or marks > max_marks:
        raise ValueError(f"Marks must be between 0 and {max_marks}.")
    return float(marks)


def calculate_result(marks):
    """Calculate total, percentage and grade without repeating calculations."""
    if not marks:
        raise ValueError("At least one subject is required.")

    validated = [validate_marks(mark) for mark in marks]
    total = sum(validated)
    maximum = len(validated) * 100
    percentage = (total / maximum) * 100

    grade = next(
        grade for minimum, grade in GRADE_CRITERIA
        if percentage >= minimum
    )

    return {
        "total": total,
        "maximum": maximum,
        "percentage": percentage,
        "grade": grade,
    }


def main():
    print("=== Grade Calculator ===")
    try:
        count = int(input("Enter number of subjects: "))
        if count <= 0:
            raise ValueError("Number of subjects must be greater than 0.")

        marks = []
        for i in range(1, count + 1):
            value = float(input(f"Enter marks for Subject {i} (0-100): "))
            marks.append(validate_marks(value))

        result = calculate_result(marks)

        print("\n--- Student Result ---")
        print(f"Total: {result['total']:.0f}/{result['maximum']}")
        print(f"Percentage: {result['percentage']:.2f}%")
        print(f"Grade: {result['grade']}")

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
