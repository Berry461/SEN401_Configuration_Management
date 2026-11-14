"""
cli.py
------
Console report (the original app.py behaviour), now reading from the
SQLite database through the repository layer.

Usage:  python cli.py
"""

from app import controllers, repository
from app.database import init_db
from app.utils import format_report


def main() -> None:
    """Print the student report from the database."""
    init_db()
    students = repository.list_students()
    print(format_report(students, controllers.build_stats(students)))


if __name__ == "__main__":
    main()
