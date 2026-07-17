"""Health endpoint tests."""

from __future__ import annotations

from fastapi.testclient import TestClient

from ragwatcher import __version__


def test_health_reports_version(client: TestClient) -> None:
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["version"] == __version__
