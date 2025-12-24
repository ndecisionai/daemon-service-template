# How to Run the Services

This project includes two runtime components: the **API service** and the **Cron service**. Both are executed using Poetry.

## Prerequisites

- Poetry installed
- Project dependencies installed (`poetry install`)

## Running the API Service

Start the API module:

```bash
poetry run python -m src.api
```

## Running the Cron Service

Start the scheduled jobs processor:

```bash
poetry run python -m src.cron
```

## Running Both Services Together

You can run each service in its own terminal session:

```bash
# Terminal 1
poetry run python -m src.api

# Terminal 2
poetry run python -m src.cron
```
