"""
app/repository.py
-----------------
Repository layer: the only module that runs SQL. Everything else works
with Student objects, so the storage could change again (e.g. to
PostgreSQL) without touching the business logic or the API.
"""

from app.database import get_connection
from app.models import Student, StudentCreate


def _row_to_student(row) -> Student:
    """Convert a database row into a validated Student."""
    return Student(id=row["id"], name=row["name"], score=row["score"])


def list_students(db_path: str | None = None) -> list[Student]:
    """Return every student, ordered by id."""
    with get_connection(db_path) as conn:
        rows = conn.execute("SELECT id, name, score FROM students ORDER BY id").fetchall()
    return [_row_to_student(r) for r in rows]


def get_student(student_id: int, db_path: str | None = None) -> Student | None:
    """Return one student by id, or None if it does not exist."""
    with get_connection(db_path) as conn:
        row = conn.execute(
            "SELECT id, name, score FROM students WHERE id = ?", (student_id,)
        ).fetchone()
    return _row_to_student(row) if row else None


def add_student(data: StudentCreate, db_path: str | None = None) -> Student:
    """Insert a new student and return it with its new id."""
    with get_connection(db_path) as conn:
        cur = conn.execute(
            "INSERT INTO students (name, score) VALUES (?, ?)", (data.name, data.score)
        )
        new_id = cur.lastrowid
    return Student(id=new_id, **data.model_dump())


def delete_student(student_id: int, db_path: str | None = None) -> bool:
    """Delete a student. Return True if a row was removed."""
    with get_connection(db_path) as conn:
        cur = conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    return cur.rowcount > 0


def count_students(db_path: str | None = None) -> int:
    """Return how many students are stored."""
    with get_connection(db_path) as conn:
        return conn.execute("SELECT COUNT(*) FROM students").fetchone()[0]
