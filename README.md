# E-Commerce API — FastAPI Backend

> A Python API foundation for e-commerce authentication and product endpoints.

## Technology

- **API:** FastAPI and Uvicorn
- **Data access:** SQLAlchemy, PostgreSQL driver, Alembic
- **Validation and auth:** Pydantic, Passlib/bcrypt, python-jose
- **Configuration:** `python-dotenv`

## Architecture

The backend entry point mounts separate authentication and product routers. SQLAlchemy provides database access, Alembic is included for schema migrations, and the auth dependencies support password hashing and token handling.

## Run locally

From `backend/`, create a Python virtual environment, install dependencies, configure the database and application settings locally, then start the API:

```bash
python -m venv .venv
# Activate the virtual environment, then:
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` for the FastAPI-generated API documentation. The repository currently contains a backend only; no web client or benchmark results are documented.

## Configuration and security

A `.env` file is present in the repository tree. Do not copy its contents into documentation; rotate any real credentials in it and move configuration to an untracked local file before further sharing.