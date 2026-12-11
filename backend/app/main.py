"""Entry point for the simulated clinic API.

Run locally:  uvicorn app.main:app --reload
API docs:     http://localhost:8000/docs
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import models  # noqa: F401  (registers the tables with Base)
from app.config import CORS_ORIGINS
from app.database import Base, engine
from app.routers import appointments, auth, patients


@asynccontextmanager
async def lifespan(_: FastAPI):
    # Creates any missing tables at startup. Swap for Alembic migrations later if needed.
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Simulated Irish Healthcare Clinic", version="0.1.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(patients.router)
app.include_router(appointments.router)


@app.get("/health", tags=["system"])
def health():
    return {"status": "ok"}
