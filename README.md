# Workflow Service

## Инфраструктура

- Python 3.12+, [uv](https://docs.astral.sh/uv/), Docker Desktop
- PostgreSQL и Redis через `docker compose`
- Postgres: `127.0.0.1:15432` (контейнер 5432)
- Redis: `6379`
- В `.env` уже есть `DATABASE_URL` и `REDIS_URL`

## Запуск

```
docker compose up -d
uv run aerich upgrade
```

Терминал 1:

```
uv run uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Терминал 2:

```
uv run taskiq worker app.broker:broker
```

API: http://127.0.0.1:8000/docs

## Тесты

Нужен запущенный Postgres (`docker compose up -d`).

```
uv run pytest
```

## Подключение к БД

- Host: `127.0.0.1`
- Port: `15432`
- Database: `workflow`
- User: `workflow`
- Password: `workflow`
- Driver: PostgreSQL

## Структура БД

- `block` — id, name, operation, parameter, created_at, updated_at
- `workflow` — id, name, created_at, updated_at
- `workflow_step` — workflow_id → workflow, block_id → block, position
- `workflow_run` — workflow_id → workflow, input_value, current_value, status, error, created_at, updated_at
- `workflow_block_run` — run_id → workflow_run, block_id → block, position, input_value, output_value, status, error, operation, parameter
- `aerich` — миграции
