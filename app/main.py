"""
app/main.py
-----------
FastAPI application: exposes the student service as a REST API.

Endpoints:
    GET    /                 health check
    GET    /students         list all students
    GET    /students/{id}    get one student
    POST   /students         add a student (validated by Pydantic)
    DELETE /students/{id}    remove a student
    GET    /stats            average, median, pass rate, highest, lowest

Interactive docs: http://localhost:8000/docs
"""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, status

from app import controllers, repository
from app.database import DB_PATH, init_db
from app.models import Student, StudentCreate, StudentStats



@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    """Make sure the database table exists when the API starts."""
    init_db()
    yield


app = FastAPI(
    title="Student Score API",
    description="SEN 401 Lab 4: re-engineered Student Score App (FastAPI + SQLite).",
    version="2.0.0",
    lifespan=lifespan,
)


@app.get("/", tags=["health"])
def health() -> dict:
    """Simple health check showing which database file is in use."""
    return {"status": "ok", "database": DB_PATH, "students": repository.count_students()}


@app.get("/students", response_model=list[Student], tags=["students"])
def list_students() -> list[Student]:
    """Return all students."""
    return repository.list_students()


@app.get("/students/{student_id}", response_model=Student, tags=["students"])
def get_student(student_id: int) -> Student:
    """Return one student, or 404 if not found."""
    student = repository.get_student(student_id)
    if student is None:
        raise HTTPException(status_code=404, detail=f"Student {student_id} not found")
    return student


@app.post(
    "/students",
    response_model=Student,
    status_code=status.HTTP_201_CREATED,
    tags=["students"],
)
def create_student(data: StudentCreate) -> Student:
    """Add a student. Scores outside 0-100 are rejected with 422."""
    return repository.add_student(data)


@app.delete("/students/{student_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["students"])
def delete_student(student_id: int) -> None:
    """Delete a student, or 404 if not found."""
    if not repository.delete_student(student_id):
        raise HTTPException(status_code=404, detail=f"Student {student_id} not found")


@app.get("/stats", response_model=StudentStats, tags=["statistics"])
def get_stats() -> StudentStats:
    """Return summary statistics for all students."""
    return controllers.build_stats(repository.list_students())
