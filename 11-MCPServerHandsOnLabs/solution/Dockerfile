FROM python:3.13.17-slim AS build
WORKDIR /build
COPY requirements.txt .
RUN python -m venv /opt/venv && /opt/venv/bin/python -m pip install --no-cache-dir -r requirements.txt

FROM python:3.13.17-slim
ENV PATH="/opt/venv/bin:$PATH" \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1
WORKDIR /app
RUN groupadd --system mcp && useradd --system --gid mcp --no-create-home mcp
COPY --from=build /opt/venv /opt/venv
COPY server.py retail.py ./
USER mcp
ENTRYPOINT ["python", "server.py"]
