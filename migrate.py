"""
migrate.py
----------
Data migration: JSON file -> SQLite database.

Reads data/students.json, validates every record with Pydantic, and
inserts it into the students table. Safe to run more than once: if the
table already has data, it is skipped (idempotent migration).

Usage:
    python migrate.py                      # uses DB_PATH or students.db
    python migrate.py --force              # wipe the table and re-import
"""

import json
import sys
from pathlib import Path

from app import repository
from app.database import DB_PATH, get_connection, init_db
from app.models import StudentCreate

SOURCE_FILE = Path(__file__).parent / "data" / "students.json"


def migrate(source: Path = SOURCE_FILE, db_path: str | None = None, force: bool = False) -> int:
    """Import students from the JSON file. Return how many were inserted."""
    init_db(db_path)

    if force:
        with get_connection(db_path) as conn:
            conn.execute("DELETE FROM students")

    if repository.count_students(db_path) > 0:
        print("Database already contains students - migration skipped.")
        return 0

    records = json.loads(source.read_text(encoding="utf-8"))
    inserted = 0
    for record in records:
        student = StudentCreate(**record)  # validation happens here
        repository.add_student(student, db_path)
        inserted += 1
    return inserted


if __name__ == "__main__":
    count = migrate(force="--force" in sys.argv)
    if count:
        print(f"Migrated {count} students from {SOURCE_FILE.name} into {DB_PATH}")
