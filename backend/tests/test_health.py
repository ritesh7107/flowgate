"""Milestone 1 tests: FastAPI app, dependency injection, and Pydantic responses."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_returns_metadata() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "app": "FlowGate AI Gateway",
        "version": "0.1.0",
        "docs_url": "/docs",
        "health_url": "/health",
    }


def test_health_reports_configured_providers() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert "sim-fast" in body["configured_providers"]
    assert "sim-pro" in body["configured_providers"]
