"""Application-build and health smoke tests."""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_app_builds_and_serves_health(client: TestClient) -> None:
    resp = client.get("/health")
    assert resp.status_code == 200
    body = resp.json()
    assert body["status"] == "ok"
    assert "version" in body


def test_frontend_index_served(client: TestClient) -> None:
    resp = client.get("/")
    assert resp.status_code == 200
    assert "RAGWatcher" in resp.text
