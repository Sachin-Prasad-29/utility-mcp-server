
FROM python:3.12-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Copy dependency files first for Docker caching
COPY pyproject.toml uv.lock ./

# Install dependencies without installing the project itself
RUN uv sync --frozen --no-dev --no-install-project

# Copy application code
COPY server.py .

# Use the virtual environment
ENV PATH="/app/.venv/bin:$PATH"

# Cloud Run provides the PORT environment variable
ENV PORT=8080

EXPOSE 8080

CMD ["python", "server.py"]
