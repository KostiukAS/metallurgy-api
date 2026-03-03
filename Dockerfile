# Builder
FROM python:3.11-slim as builder

RUN apt-get update && apt-get install -y --no-install-recommends gcc libpq-dev && rm -rf /var/lib/apt/lists/*

WORKDIR /build

# Virtual environment
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Runner
FROM python:3.11-slim as runner

RUN apt-get update && apt-get install -y --no-install-recommends libpq5 && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY --from=builder /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Code
COPY src/ ./src/
COPY migrations/ ./migrations/
COPY alembic.ini .

RUN useradd -m appuser && chown -R appuser /app
USER appuser

EXPOSE 8080

# Launch command
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8080"]
