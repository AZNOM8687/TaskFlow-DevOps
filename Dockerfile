FROM python:3.12-slim AS dependencies

WORKDIR /build
COPY requirements-runtime.txt .
RUN python -m venv /opt/venv \
    && /opt/venv/bin/pip install --no-cache-dir -r requirements-runtime.txt

FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
WORKDIR /app
RUN useradd --system --uid 10001 appuser
COPY --from=dependencies /opt/venv /opt/venv
COPY app ./app
USER appuser
EXPOSE 8000
CMD ["/opt/venv/bin/python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
