"""
app/database.py
---------------
Database access setup. Replaces the hard-coded Python list used in
v1.0/v1.1 with a SQLite database file.

The file location comes from the DB_PATH environment variable so the
same code runs locally (students.db) and in Docker (/data/students.db).
"""

import os
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager

DB_PATH: str = os.getenv("DB_PATH", "students.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS students (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    name  TEXT    NOT NULL,
    score REAL    NOT NULL CHECK (score BETWEEN 0 AND 100)
);
"""


@contextmanager
def get_connection(db_path: str | None = None) -> Iterator[sqlite3.Connection]:
    """Open a SQLite connection, commit on success, always close."""
    conn = sqlite3.connect(db_path or DB_PATH)
    conn.row_factory = sqlite3.Row  # rows behave like dicts
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db(db_path: str | None = None) -> None:
    """Create the students table if it does not exist yet."""
    path = db_path or DB_PATH
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with get_connection(path) as conn:
        conn.executescript(SCHEMA)
