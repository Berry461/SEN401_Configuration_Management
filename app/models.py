"""
app/models.py
-------------
Data models (the "M" layer). Pydantic validates every student that enters
the system, whether it comes from the JSON migration or the REST API.
"""

from pydantic import BaseModel, Field

MIN_SCORE: float = 0
MAX_SCORE: float = 100
PASS_MARK: float = 60


class StudentCreate(BaseModel):
    """Input model: the fields a client sends to create a student."""

    name: str = Field(min_length=1, max_length=100, examples=["Ngozi Adeyemi"])
    score: float = Field(ge=MIN_SCORE, le=MAX_SCORE, examples=[72])


class Student(StudentCreate):
    """Stored model: a student record with its database id."""

    id: int

    @property
    def passed(self) -> bool:
        """True if the score meets the pass mark."""
        return self.score >= PASS_MARK


class StudentStats(BaseModel):
    """Summary statistics returned by the /stats endpoint."""

    count: int
    average: float
    median: float
    pass_rate: float
    highest: Student | None
    lowest: Student | None
