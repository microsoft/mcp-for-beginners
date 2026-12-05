# UNVERIFIED: this image wasn't built while writing the lab. See ../../README.md before deploying.
FROM python:3.13.17-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY server.py .
RUN useradd --uid 10001 --no-create-home --shell /usr/sbin/nologin mcp
USER 10001

EXPOSE 8000
# Public mode: the server refuses to start without TWO_REPLICAS_TOKENS_JSON and TWO_REPLICAS_ALLOWED_HOSTS.
CMD ["python", "server.py", "--host", "0.0.0.0", "--port", "8000", "--store", "/data/baskets.sqlite3"]
