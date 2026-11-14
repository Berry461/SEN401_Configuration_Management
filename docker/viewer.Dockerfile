# docker/viewer.Dockerfile - database service
# Runs sqlite-web, a web interface for browsing the SQLite database
# that the API writes to (shared through the "db-data" volume).
FROM python:3.12-slim

RUN pip install --no-cache-dir sqlite-web

EXPOSE 8080

CMD ["sqlite_web", "--host", "0.0.0.0", "--port", "8080", "--no-browser", "/data/students.db"]
