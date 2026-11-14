"""Unit tests for the business logic and the JSON -> SQLite migration."""

from app import controllers, repository
from app.models import Student, StudentCreate
from migrate import migrate

STUDENTS = [
    Student(id=1, name="A", score=78),
    Student(id=2, name="B", score=59),
    Student(id=3, name="C", score=91),
]


def test_stats_values():
    stats = controllers.build_stats(STUDENTS)
    assert stats.count == 3
    assert stats.average == 76.0
    assert stats.median == 78.0
    assert stats.pass_rate == 66.7
    assert stats.highest.name == "C"
    assert stats.lowest.name == "B"


def test_empty_list_does_not_crash():
    stats = controllers.build_stats([])
    assert stats.count == 0 and stats.average == 0.0 and stats.highest is None


def test_migration_and_repository(tmp_path):
    db = str(tmp_path / "test.db")
    assert migrate(db_path=db) == 5
    assert migrate(db_path=db) == 0  # second run is skipped
    added = repository.add_student(StudentCreate(name="New", score=70), db)
    assert repository.get_student(added.id, db).name == "New"
    assert repository.delete_student(added.id, db) is True
    assert repository.count_students(db) == 5
