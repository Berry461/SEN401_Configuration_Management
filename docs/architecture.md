# Lab 4 – Reverse Engineering and Re-engineering Notes

## 1. Reverse engineering: the original application (v1.1)

### Inventory of functions and classes

| Module | Element | Type | Purpose |
|---|---|---|---|
| `app.py` | `print_header()` | function | Prints the report title |
| `app.py` | `print_student_table()` | function | Prints one row per student |
| `app.py` | `print_summary()` | function | Prints statistics |
| `app.py` | `main()` | function | Entry point |
| `students.py` | `Student` | class (Pydantic) | Student record with score validation |
| `students.py` | `_STUDENT_RECORDS` | data | Hard-coded list of students |
| `students.py` | `get_students()` | function | Returns the student list |
| `students.py` | `average_score()`, `median_score()`, `pass_rate()` | functions | Statistics |
| `utils/helpers.py` | `highest_score()`, `lowest_score()` | functions | Top / bottom student |

### Dependency diagram (before)

```mermaid
graph TD
    A[app.py<br/>presentation + entry point] --> S[students.py<br/>data + model + statistics]
    A --> H[utils/helpers.py<br/>highest / lowest]
    H --> S
    S --> D[(Hard-coded Python list)]
```

### Problems found (code smells / coupling)

1. **Data hard-coded in source code** – adding a student means editing and redeploying `students.py`.
2. **Mixed responsibilities in `students.py`** – it holds the data, the model *and* the statistics (low cohesion).
3. **Statistics split across two modules** – highest/lowest live in `utils/helpers.py` but average/median in `students.py`; related logic is scattered.
4. **Circular-style coupling** – `helpers.py` imports `Student` from `students.py`, while `app.py` imports both.
5. **Presentation tied to the console** – the only way to use the data is `python app.py`; no other system can access it.
6. **No persistence** – changes are lost when the program ends.
7. **Same pattern repeated in Lab 3** (`inventory.py` + `helpers.py`), so the same fixes apply there.

## 2. Re-engineered architecture (v2.0)

### Layered structure

| Layer | Module | Responsibility |
|---|---|---|
| Model | `app/models.py` | Pydantic models + constants (validation in one place) |
| Data access | `app/database.py` | SQLite connection and schema |
| Data access | `app/repository.py` | All SQL (CRUD) – the only module that touches the DB |
| Business logic | `app/controllers.py` | Statistics (pure functions, no SQL, no HTTP) |
| Presentation | `app/utils.py` | Console report formatting |
| Presentation | `app/main.py` | FastAPI REST endpoints |
| Tools | `migrate.py` | JSON → SQLite migration |
| Tools | `cli.py` | Console report from the database |

### Dependency diagram (after)

```mermaid
graph TD
    MAIN[app/main.py<br/>FastAPI REST API] --> CTRL[app/controllers.py<br/>statistics]
    MAIN --> REPO[app/repository.py<br/>CRUD / SQL]
    CLI[cli.py<br/>console report] --> CTRL
    CLI --> REPO
    CLI --> UTIL[app/utils.py<br/>formatting]
    MIG[migrate.py<br/>JSON → SQLite] --> REPO
    MIG --> JSON[(data/students.json)]
    REPO --> DB[app/database.py]
    DB --> SQLITE[(SQLite: students.db)]
    CTRL --> MOD[app/models.py<br/>Pydantic models]
    REPO --> MOD
    UTIL --> MOD
    MAIN --> MOD
```

Dependencies now flow in **one direction** (presentation → logic → data → model), with no cycles.

### Deployment diagram (Docker Compose)

```mermaid
graph LR
    U[Browser] -->|:8000| API[api container<br/>FastAPI + uvicorn]
    U -->|:8080| VIEW[db-viewer container<br/>sqlite-web]
    MIGR[migrate container<br/>runs once] --> VOL[(db-data volume<br/>students.db)]
    API --> VOL
    VIEW --> VOL
```

### Improvements achieved

- **Separation of concerns:** each module has one job.
- **DRY:** one `_scores()` helper feeds every statistic; one `_row_to_student()` converts DB rows.
- **Type hints and docstrings** on every function and class.
- **Persistence:** data lives in SQLite, not in source code.
- **Interoperability:** any client can use the REST API (`/students`, `/stats`).
- **Testability:** business logic is pure, covered by `pytest`.
- **Reproducible deployment:** `docker compose up` runs the whole system anywhere.
