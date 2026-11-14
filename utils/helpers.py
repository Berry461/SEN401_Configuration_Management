# utils/helpers.py
# Helper functions for working with student scores.


def highest_score(student_list):
    # FIX (corrective): an empty list used to raise IndexError.
    if not student_list:
        return None
    best = student_list[0]
    for s in student_list:
        if s["score"] > best["score"]:
            best = s
    return best


def lowest_score(student_list):
    # FIX (corrective): an empty list used to raise IndexError.
    if not student_list:
        return None
    worst = student_list[0]
    for s in student_list:
        if s["score"] < worst["score"]:
            worst = s
    return worst
