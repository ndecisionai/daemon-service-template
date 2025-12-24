FROM python:3.11-slim
WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends \
  curl=8.14.1-2+deb13u2 \
  build-essential=12.12 \
  && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml poetry.lock* /app/

SHELL ["/bin/bash", "-o", "pipefail", "-c"]

RUN curl -sSL https://install.python-poetry.org | python - \
  && export PATH="$HOME/.local/bin:$PATH"

RUN export PATH="${HOME}/.local/bin:${PATH}" \
  && "${HOME}/.local/bin/poetry" config virtualenvs.create false --local \
  && "${HOME}/.local/bin/poetry" install --only main --no-interaction --no-ansi

COPY . /app

RUN adduser --disabled-password --gecos "" appuser && chown -R appuser /app
USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD curl -f http://localhost:8000/health || exit 1

CMD ["gunicorn", "-b", "0.0.0.0:8000", "src.api.app:app"]
