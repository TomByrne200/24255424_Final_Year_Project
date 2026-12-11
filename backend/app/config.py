"""Application settings, read from environment variables.

Values come from the .env file via docker-compose. The defaults here are for
local development only.
"""
import os

# PostgreSQL in Docker, e.g. postgresql+psycopg://user:pass@db:5432/clinic
# Falls back to a local SQLite file so the API and tests can run without Docker.
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./dev.db")

# Origins allowed to call the API from a browser (the React frontend).
CORS_ORIGINS = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",")
    if origin.strip()
]
