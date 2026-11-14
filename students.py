"""
students.py
-----------
Data module for the Student Score App.

Holds the Student data model, the sample student records, and the
statistics functions used by the report in app.py.

Maintenance history:
    v1.1 Corrective  - empty student lists no longer crash the statistics.
    v1.1 Adaptive    - Python 3.12 type hints; Pydantic validation of scores.
    v1.1 Perfective  - added median score and pass rate.
    v1.1 Preventive  - refactored into documented, single-purpose functions.
"""

import statistics

from pydantic import BaseModel, Field

# Constants: kept in one place so they are easy to change later.
MIN_SCORE: float = 0
MAX_SCORE: float = 100
PASS_MARK: float = 60


class Student(BaseModel):
    """A single student record, validated by Pydantic.

    Attributes:
        name: The student's full name (must not be empty).
        score: The student's score, between MIN_SCORE and MAX_SCORE.
    """

    name: str = Field(min_length=1)
    score: float = Field(ge=MIN_SCORE, le=MAX_SCORE)

    def has_passed(self, pass_mark: float = PASS_MARK) -> bool:
        """Return True if the student's score meets the pass mark."""
        return self.score >= pass_mark


# Sample data used by the demo application.
_STUDENT_RECORDS: list[dict] = [
    {"name": "Adaeze Okafor", "score": 78},
    {"name": "Tunde Bakare", "score": 65},
    {"name": "Chidi Nwosu", "score": 91},
    {"name": "Fatima Bello", "score": 84},
    {"name": "Emeka Obi", "score": 59},
]


def get_students() -> list[Student]:
    """Load the sample records and return them as validated Student objects."""
    return [Student(**record) for record in _STUDENT_RECORDS]


def _scores(student_list: list[Student]) -> list[float]:
    """Return just the scores from a list of students (shared helper)."""
    return [s.score for s in student_list]


def average_score(student_list: list[Student]) -> float:
    """Return the mean score, or 0.0 if the list is empty."""
    scores = _scores(student_list)
    return statistics.mean(scores) if scores else 0.0


def median_score(student_list: list[Student]) -> float:
    """Return the median score, or 0.0 if the list is empty."""
    scores = _scores(student_list)
    return statistics.median(scores) if scores else 0.0


def pass_rate(student_list: list[Student], pass_mark: float = PASS_MARK) -> float:
    """Return the percentage of students who passed, or 0.0 if the list is empty."""
    if not student_list:
        return 0.0
    passed = sum(1 for s in student_list if s.has_passed(pass_mark))
    return passed / len(student_list) * 100
