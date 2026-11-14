"""
utils/helpers.py
----------------
Utility functions for finding the top and bottom students.
"""

from students import Student


def highest_score(student_list: list[Student]) -> Student | None:
    """Return the student with the highest score, or None if the list is empty."""
    if not student_list:
        return None
    return max(student_list, key=lambda s: s.score)


def lowest_score(student_list: list[Student]) -> Student | None:
    """Return the student with the lowest score, or None if the list is empty."""
    if not student_list:
        return None
    return min(student_list, key=lambda s: s.score)
