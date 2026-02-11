# Set the default goal to "help" so that running "make" without arguments will display the help message.
.DEFAULT_GOAL := help

# ====================================================================================
# HELP
# ====================================================================================
.PHONY: help
help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'

# ====================================================================================
# ENVIRONMENT
# ====================================================================================
.PHONY: install
install: ## Install dependencies using uv
	uv sync

.PHONY: setup
setup: install ## Setup project (install deps and copy .env)
	cp .env.example .env

# ====================================================================================
# DEVELOPMENT
# ====================================================================================
.PHONY: dev
dev: ## Run the application in development mode
	uv run uvicorn app.main:app --reload

.PHONY: run
run: ## Run the application in production mode
	uv run uvicorn app.main:app

# ====================================================================================
# DATABASE & DOCKER
# ====================================================================================
.PHONY: up
up: ## Start the database container
	docker compose up -d

.PHONY: down
down: ## Stop the database container
	docker compose down

.PHONY: logs
logs: ## View database logs
	docker compose logs -f

.PHONY: db-shell
db-shell: ## Connect to the database shell
	docker compose exec postgres psql -U postgres -d fastapi_demo

# ====================================================================================
# MIGRATIONS
# ====================================================================================
.PHONY: migration
migration: ## Create a new migration (usage: make migration msg="message")
	uv run alembic revision --autogenerate -m "$(msg)"

.PHONY: migrate
migrate: ## Apply latest migrations
	uv run alembic upgrade head

.PHONY: downgrade
downgrade: ## Downgrade one revision
	uv run alembic downgrade -1

.PHONY: history
history: ## Show migration history
	uv run alembic history

# ====================================================================================
# CODE QUALITY
# ====================================================================================
.PHONY: lint
lint: ## Run linting check
	uv run ruff check .

.PHONY: format
format: ## Format code
	uv run ruff format .

.PHONY: fix
fix: ## Fix linting issues and format code
	uv run ruff check --fix .
	uv run ruff format .

# ====================================================================================
# TESTING
# ====================================================================================
.PHONY: test
test: ## Run tests (requires pytest)
	uv run pytest

.PHONY: test-cov
test-cov: ## Run tests with coverage
	uv run pytest --cov=app --cov-report=term-missing
