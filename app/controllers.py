"""
app/controllers.py
------------------
Business logic: statistics about students. These functions are pure
(no SQL, no HTTP), which makes them easy to test and re-use from both
the REST API and the console report.

DRY: every statistic reads scores through the single _scores() helper,
replacing the repeated loops from the original students.py/helpers.py.
"""

import statistics

from app.models import PASS_MARK, Student, StudentStats


def _scores(students: list[Student]) -> list[float]:
    """Return just the scores (shared by all statistics)."""
    return [s.score for s in students]


def average_score(students: list[Student]) -> float:
    """Mean score, or 0.0 for an empty list."""
    scores = _scores(students)
    return round(statistics.mean(scores), 2) if scores else 0.0


def median_score(students: list[Student]) -> float:
    """Median score, or 0.0 for an empty list."""
    scores = _scores(students)
    return float(statistics.median(scores)) if scores else 0.0


def pass_rate(students: list[Student], pass_mark: float = PASS_MARK) -> float:
    """Percentage of students at or above the pass mark."""
    if not students:
        return 0.0
    passed = sum(1 for s in students if s.score >= pass_mark)
    return round(passed / len(students) * 100, 1)


def highest_score(students: list[Student]) -> Student | None:
    """Student with the highest score, or None for an empty list."""
    return max(students, key=lambda s: s.score) if students else None


def lowest_score(students: list[Student]) -> Student | None:
    """Student with the lowest score, or None for an empty list."""
    return min(students, key=lambda s: s.score) if students else None


def build_stats(students: list[Student]) -> StudentStats:
    """Collect every statistic into one StudentStats object."""
    return StudentStats(
        count=len(students),
        average=average_score(students),
        median=median_score(students),
        pass_rate=pass_rate(students),
        highest=highest_score(students),
        lowest=lowest_score(students),
    )
