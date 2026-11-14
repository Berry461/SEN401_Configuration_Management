# utils/helpers.py
# Helper functions for working with student scores.

from students import Student


def highest_score(student_list: list[Student]) -> Student | None:
    if not student_list:
        return None
    return max(student_list, key=lambda s: s.score)


def lowest_score(student_list: list[Student]) -> Student | None:
    if not student_list:
        return None
    return min(student_list, key=lambda s: s.score)
