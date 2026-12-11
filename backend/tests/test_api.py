"""Smoke tests for the skeleton API.

These check the system works. Security tests for the assessment stages
should go in their own files, e.g. tests/security/.
"""
from fastapi.testclient import TestClient

from app.main import app
from app.seed import seed


def _client() -> TestClient:
    seed()
    return TestClient(app)


def test_health():
    with _client() as client:
        assert client.get("/health").json() == {"status": "ok"}


def test_login_and_list_patients():
    with _client() as client:
        response = client.post("/auth/login", json={"username": "gp.murphy", "password": "changeme"})
        assert response.status_code == 200
        token = response.json()["access_token"]

        patients = client.get("/patients", headers={"Authorization": f"Bearer {token}"})
        assert patients.status_code == 200
        assert len(patients.json()) == 50


def test_wrong_password_rejected():
    with _client() as client:
        response = client.post("/auth/login", json={"username": "gp.murphy", "password": "wrong"})
        assert response.status_code == 401


def test_patients_require_login():
    with _client() as client:
        assert client.get("/patients").status_code == 401
