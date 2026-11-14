# students.py
# Data module: holds the list of students and their scores.
# Adaptive maintenance: updated for Python 3.12 (built-in generic types,
# "X | None" unions) and added Pydantic data validation.
# Perfective maintenance: added median score and pass-rate statistics.

import statistics

from pydantic import BaseModel, Field


class Student(BaseModel):
    name: str = Field(min_length=1)
    score: float = Field(ge=0, le=100)  # scores must be between 0 and 100


students: list[Student] = [
    Student(name="Adaeze Okafor", score=78),
    Student(name="Tunde Bakare", score=65),
    Student(name="Chidi Nwosu", score=91),
    Student(name="Fatima Bello", score=84),
    Student(name="Emeka Obi", score=59),
]


def get_students() -> list[Student]:
    return students


def average_score(student_list: list[Student]) -> float:
    if not student_list:
        return 0.0
    total = 0.0
    for s in student_list:
        total = total + s.score
    return total / len(student_list)


def median_score(student_list: list[Student]) -> float:
    if not student_list:
        return 0.0
    return statistics.median(s.score for s in student_list)


def pass_rate(student_list: list[Student], pass_mark: float = 60) -> float:
    if not student_list:
        return 0.0
    passed = [s for s in student_list if s.score >= pass_mark]
    return len(passed) / len(student_list) * 100
