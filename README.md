# SEN401 Configuration Management – Student Score App

A small modular Python application used for the SEN 401 Software Configuration
Management and Maintenance lab assessment.

## Project structure

```
SEN401_Configuration_Management/
├── app.py             # Entry point: prints a student score report
├── students.py        # Data module: list of students (name, score) and average
├── utils/
│   ├── __init__.py    # Marks utils as a Python package
│   └── helpers.py     # Helpers: highest_score(), lowest_score()
├── requirements.txt   # Python dependencies
└── README.md          # This file
```

## Requirements

- Python 3.12 or later
- Install dependencies: `pip install -r requirements.txt`

## How to run

```bash
python app.py
```

## Versions

| Version | Description |
|---------|-------------|
| v1.0    | Baseline release: student list, average, highest and lowest score |
| v1.1    | Maintenance release: empty-list fix, Pydantic validation, median and pass rate, refactor |
