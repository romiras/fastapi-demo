# FastAPI Demo - Production-Ready Boilerplate

A clean, production-ready FastAPI boilerplate with **FastAPI + SQLAlchemy 2.0 (AsyncPG) + Alembic + Pydantic 2.0**.

## Features

- ✅ **Async-first**: Full async/await support with AsyncPG
- ✅ **Type-safe**: Strict typing with MyPy compatibility
- ✅ **Modern stack**: FastAPI, SQLAlchemy 2.0, Pydantic 2.0
- ✅ **Database migrations**: Alembic with async support
- ✅ **Authentication**: JWT-based auth with bcrypt password hashing
- ✅ **Configuration**: Pydantic Settings with .env support
- ✅ **CORS**: Configurable CORS middleware
- ✅ **Docker**: Docker Compose for local PostgreSQL

## Project Structure

```
fastapi-demo/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── db.py                   # Database session management
│   ├── core/
│   │   ├── config.py          # Pydantic settings
│   │   └── security.py        # JWT & password hashing
│   ├── models/
│   │   ├── base.py            # SQLAlchemy Base
│   │   └── user.py            # User model
│   ├── schemas/
│   │   ├── user.py            # User Pydantic schemas
│   │   └── token.py           # Token schemas
│   └── api/
│       ├── deps.py            # API dependencies
│       └── v1/
│           ├── api.py         # Router aggregator
│           └── endpoints/
│               ├── auth.py    # Authentication endpoints
│               └── users.py   # User CRUD endpoints
├── alembic/                    # Database migrations
├── docker-compose.yml          # PostgreSQL service
├── .env                        # Environment variables
└── pyproject.toml             # Dependencies (uv)
```

## Quick Start

### 1. Prerequisites

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) package manager
- Docker & Docker Compose

### 2. Setup

```bash
# Clone the repository
git clone <your-repo-url>
cd fastapi-demo

# Install dependencies
uv sync

# Copy environment file
cp .env.example .env

# Start PostgreSQL
docker compose up -d

# Run migrations
uv run alembic upgrade head
```

### 3. Run the Application

```bash
# Development mode with auto-reload
uv run uvicorn app.main:app --reload

# Or using the main.py entry point
uv run python -m app.main
```

The API will be available at:
- **API**: http://localhost:8000
- **Interactive docs**: http://localhost:8000/docs
- **Health check**: http://localhost:8000/health

## API Endpoints

### Authentication

- `POST /api/v1/auth/login` - Login with email/password, returns JWT token

### Users

- `POST /api/v1/users/` - Create new user
- `GET /api/v1/users/me` - Get current user profile
- `GET /api/v1/users/{user_id}` - Get user by ID (requires auth)
- `PATCH /api/v1/users/me` - Update current user
- `DELETE /api/v1/users/{user_id}` - Delete user (superuser only)

## Usage Example

### 1. Create a User

```bash
curl -X POST "http://localhost:8000/api/v1/users/" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "strongpassword123",
    "full_name": "John Doe"
  }'
```

### 2. Login

```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=user@example.com&password=strongpassword123"
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 3. Access Protected Endpoint

```bash
curl -X GET "http://localhost:8000/api/v1/users/me" \
  -H "Authorization: Bearer <your-token>"
```

## Database Migrations

```bash
# Create a new migration
uv run alembic revision --autogenerate -m "Description of changes"

# Apply migrations
uv run alembic upgrade head

# Rollback one migration
uv run alembic downgrade -1

# View migration history
uv run alembic history
```

## Configuration

Environment variables are configured in `.env`:

## Docker Deployment

```bash
# Start the stack (App + DB)
docker compose up -d

# View logs
docker compose logs -f
```

## Development

### Code Quality

```bash
# Lint with ruff
uv run ruff check .

# Format with ruff
uv run ruff format .

# Run tests (when implemented)
uv run pytest
```

### Adding New Models

1. Create model in `app/models/`
2. Import in `app/models/__init__.py`
3. Import in `alembic/env.py` for autogenerate
4. Create migration: `uv run alembic revision --autogenerate -m "Add model"`
5. Apply migration: `uv run alembic upgrade head`

## Production Deployment

### Security Checklist

- [ ] Change `SECRET_KEY` to a secure random value
    ```bash
    openssl rand -hex 32
    ```
- [ ] Set `DEBUG=False`
- [ ] Use strong database credentials
- [ ] Use environment-specific `.env` files
- [ ] Configure proper CORS origins
- [ ] Use HTTPS
- [ ] Set up proper logging
- [ ] Configure rate limiting

## License

MIT

## Credits

This project is based on [grillazz/fastapi-sqlalchemy-asyncpg](https://github.com/grillazz/fastapi-sqlalchemy-asyncpg).
