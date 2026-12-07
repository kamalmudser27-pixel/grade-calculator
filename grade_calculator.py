"""Grade calculator.

Enter your subject scores one by one, and the program computes
your average percentage and a letter grade.

Run with: python grade_calculator.py
"""


def letter_grade(percentage):
    """Convert a percentage into a letter grade."""
    if percentage >= 90:
        return "A"
    if percentage >= 80:
        return "B"
    if percentage >= 70:
        return "C"
    if percentage >= 60:
        return "D"
    return "F"


def main():
    print("Grade calculator")
    print("Enter your subject scores (0-100), one per line.")
    print("Type 'done' when you have entered all of them.\n")

    scores = []
    while True:
        entry = input("Score: ").strip().lower()
        if entry == "done":
            break
        try:
            score = float(entry)
        except ValueError:
            print("  Please enter a number, or 'done'.")
            continue
        if not 0 <= score <= 100:
            print("  Scores must be between 0 and 100.")
            continue
        scores.append(score)

    if not scores:
        print("No scores entered.")
        return

    average = sum(scores) / len(scores)
    grade = letter_grade(average)

    print(f"\nSubjects entered: {len(scores)}")
    print(f"Average: {average:.1f}%")
    print(f"Letter grade: {grade}")


if __name__ == "__main__":
    main()
