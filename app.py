# app.py
# Main script: runs the Student Score demo application.

from students import get_students, average_score
from utils.helpers import highest_score, lowest_score


def main():
    students = get_students()

    print("Student Score Report")
    print("--------------------")
    if not students:
        print("No students found.")
        return

    for s in students:
        print(s["name"], "-", s["score"])

    print()
    print("Average score:", average_score(students))

    top = highest_score(students)
    print("Highest score:", top["name"], top["score"])

    bottom = lowest_score(students)
    print("Lowest score:", bottom["name"], bottom["score"])


if __name__ == "__main__":
    main()
