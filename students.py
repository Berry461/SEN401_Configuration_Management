# students.py
# Data module: holds the list of students and their scores.

students = [
    {"name": "Adaeze Okafor", "score": 78},
    {"name": "Tunde Bakare", "score": 65},
    {"name": "Chidi Nwosu", "score": 91},
    {"name": "Fatima Bello", "score": 84},
    {"name": "Emeka Obi", "score": 59},
]


def get_students():
    return students


def average_score(student_list):
    # FIX (corrective): an empty list used to raise ZeroDivisionError.
    if not student_list:
        return 0.0
    total = 0
    for s in student_list:
        total = total + s["score"]
    return total / len(student_list)
