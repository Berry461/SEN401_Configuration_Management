# app.py
# Main script: runs the Student Score demo application.
# Perfective maintenance: formatted table output and extra statistics.

from students import get_students, average_score, median_score, pass_rate
from utils.helpers import highest_score, lowest_score


def main() -> None:
    students = get_students()

    print("=" * 40)
    print(f"{'STUDENT SCORE REPORT':^40}")
    print("=" * 40)
    if not students:
        print("No students found.")
        return

    print(f"{'No.':<5}{'Name':<22}{'Score':>7}  {'Status'}")
    print("-" * 40)
    for i, s in enumerate(students, start=1):
        status = "PASS" if s.score >= 60 else "FAIL"
        print(f"{i:<5}{s.name:<22}{s.score:>6.1f}  {status}")
    print("-" * 40)

    top = highest_score(students)
    bottom = lowest_score(students)
    print(f"{'Average score:':<20}{average_score(students):>8.2f}")
    print(f"{'Median score:':<20}{median_score(students):>8.2f}")
    print(f"{'Pass rate:':<20}{pass_rate(students):>7.1f}%")
    print(f"{'Highest score:':<20}{top.score:>8.1f}  ({top.name})")
    print(f"{'Lowest score:':<20}{bottom.score:>8.1f}  ({bottom.name})")
    print("=" * 40)


if __name__ == "__main__":
    main()
