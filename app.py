"""
app.py
------
Entry point for the Student Score App. Prints a formatted report of
student scores and summary statistics.

Run with:  python app.py
"""

from students import (
    Student,
    average_score,
    get_students,
    median_score,
    pass_rate,
)
from utils.helpers import highest_score, lowest_score

LINE_WIDTH = 40


def print_header() -> None:
    """Print the report title."""
    print("=" * LINE_WIDTH)
    print(f"{'STUDENT SCORE REPORT':^{LINE_WIDTH}}")
    print("=" * LINE_WIDTH)


def print_student_table(students: list[Student]) -> None:
    """Print one row per student with their score and pass/fail status."""
    print(f"{'No.':<5}{'Name':<22}{'Score':>7}  {'Status'}")
    print("-" * LINE_WIDTH)
    for i, s in enumerate(students, start=1):
        status = "PASS" if s.has_passed() else "FAIL"
        print(f"{i:<5}{s.name:<22}{s.score:>6.1f}  {status}")
    print("-" * LINE_WIDTH)


def print_summary(students: list[Student]) -> None:
    """Print the summary statistics for the class."""
    top = highest_score(students)
    bottom = lowest_score(students)
    print(f"{'Average score:':<20}{average_score(students):>8.2f}")
    print(f"{'Median score:':<20}{median_score(students):>8.2f}")
    print(f"{'Pass rate:':<20}{pass_rate(students):>7.1f}%")
    print(f"{'Highest score:':<20}{top.score:>8.1f}  ({top.name})")
    print(f"{'Lowest score:':<20}{bottom.score:>8.1f}  ({bottom.name})")
    print("=" * LINE_WIDTH)


def main() -> None:
    """Load the students and print the full report."""
    students = get_students()
    print_header()
    if not students:
        print("No students found.")
        return
    print_student_table(students)
    print_summary(students)


if __name__ == "__main__":
    main()
