docker exec -it 9f06a6159ce4 psql -U postgres -d verbs_db

.PHONY: help up down restart logs ps db-shell db-reset \
        migrate migration downgrade history current \
        api install

# Default command
.DEFAULT_GOAL := help

# Docker
up: ## Start PostgreSQL
	docker compose up -d

down: ## Stop containers
	docker compose down

restart: ## Restart containers
	docker compose restart

logs: ## Follow PostgreSQL logs
	docker compose logs -f db

ps: ## Show running containers
	docker compose ps

db-shell: ## Open PostgreSQL shell
	docker exec -it verbs-db psql -U postgres -d verbs_db

db-reset: ## Delete database volume and recreate PostgreSQL (DESTRUCTIVE)
	docker compose down -v
	docker compose up -d

# Alembic
migration: ## Create migration (usage: make migration msg="add users")
	uv run alembic revision --autogenerate -m "$(msg)"

migrate: ## Apply all pending migrations
	uv run alembic upgrade head

downgrade: ## Roll back one migration
	uv run alembic downgrade -1

history: ## Show migration history
	uv run alembic history

current: ## Show current database revision
	uv run alembic current

# FastAPI
api: ## Start FastAPI development server
	uv run fastapi dev

install: ## Install dependencies
	uv sync

# Help
help: ## Show available commands
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
	awk 'BEGIN {FS = ":.*?## "}; {printf "  %-15s %s\n", $$1, $$2}'
