# SEN401 Configuration Management – Student Score App

Python application used for the SEN 401 Software Configuration Management
and Maintenance lab assessment.

| Version | Description |
|---------|-------------|
| v1.0 | Baseline: console app with hard-coded student list |
| v1.1 | Maintenance: empty-list fix, Pydantic validation, median/pass rate, refactor |
| v2.0 | Re-engineering: layered modules, JSON → SQLite migration, FastAPI REST API, Docker Compose |

## Project structure (v2.0)

```
├── app/
│   ├── models.py        # Pydantic models (Student, StudentCreate, StudentStats)
│   ├── database.py      # SQLite connection + schema
│   ├── repository.py    # CRUD – the only module that runs SQL
│   ├── controllers.py   # Business logic: statistics
│   ├── utils.py         # Console report formatting
│   └── main.py          # FastAPI endpoints
├── data/students.json   # Source data (migrated into SQLite)
├── migrate.py           # JSON → SQLite migration
├── cli.py               # Console report from the database
├── tests/               # pytest unit tests
├── docs/architecture.md # Reverse-engineering notes + UML/dependency diagrams
├── Dockerfile           # API image
├── docker/viewer.Dockerfile  # Database viewer image (sqlite-web)
└── docker-compose.yml   # migrate + api + db-viewer
```

## Run with Docker (recommended)

```bash
docker compose up --build
```

- API docs (Swagger): http://localhost:8000/docs
- Statistics: http://localhost:8000/stats
- Database browser: http://localhost:8080

Stop with `Ctrl+C`, then `docker compose down` (add `-v` to delete the database volume).

## Run locally without Docker

```bash
pip install -r requirements.txt
python migrate.py          # creates students.db from data/students.json
python cli.py              # console report
uvicorn app.main:app --reload
python -m pytest           # run tests
```

## API endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/` | Health check |
| GET | `/students` | List students |
| GET | `/students/{id}` | Get one student |
| POST | `/students` | Add a student (score must be 0–100) |
| DELETE | `/students/{id}` | Delete a student |
| GET | `/stats` | Count, average, median, pass rate, highest, lowest |
