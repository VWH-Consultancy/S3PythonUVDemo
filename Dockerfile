FROM ghcr.io/astral-sh/uv:python3.13-bookworm-slim

WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --locked
COPY app.py .

CMD ["uv", "run", "--locked", "app.py"]
