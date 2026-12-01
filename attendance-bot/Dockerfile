# Optional: Docker image for local runs or other hosts.
# Render deploys this project natively (runtime: python), so this file is
# NOT required for the standard Render deployment.
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN useradd --create-home appuser && chown -R appuser:appuser /app
USER appuser

# Render injects PORT; default 10000 for local runs.
EXPOSE 10000

CMD ["python", "main.py"]
