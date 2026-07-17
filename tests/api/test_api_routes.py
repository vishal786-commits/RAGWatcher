"""Placeholder-router behaviour tests."""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_evaluation_metrics_listed(client: TestClient) -> None:
    resp = client.get("/api/evaluation/metrics")
    assert resp.status_code == 200
    metrics = resp.json()
    assert isinstance(metrics, list)
    assert "faithfulness" in metrics


def test_monitoring_snapshot_shape(client: TestClient) -> None:
    resp = client.get("/api/monitoring/snapshot")
    assert resp.status_code == 200
    assert "average_latency_ms" in resp.json()


def test_analytics_summary_shape(client: TestClient) -> None:
    resp = client.get("/api/analytics/summary")
    assert resp.status_code == 200
    assert "total_queries" in resp.json()


def test_documents_list_empty(client: TestClient) -> None:
    resp = client.get("/api/documents")
    assert resp.status_code == 200
    assert resp.json()["items"] == []


def test_chat_not_implemented_yet(client: TestClient) -> None:
    resp = client.post("/api/chat", json={"question": "What is the policy?"})
    assert resp.status_code == 501
    assert resp.json()["error"]["code"] == "not_implemented_yet"
