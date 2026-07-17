"""Router behaviour tests."""

from __future__ import annotations

from datetime import datetime

from fastapi.testclient import TestClient

from ragwatcher.core.dependencies import get_chat_service, get_retriever
from ragwatcher.core.types import (
    Chunk,
    GenerationResult,
    PipelineContext,
    RetrievedChunk,
)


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


class _FakeChatService:
    def answer(self, question: str, *, evaluate: bool = False) -> PipelineContext:
        return PipelineContext(
            request_id="req_test",
            question=question,
            created_at=datetime(2026, 1, 1),
            generation=GenerationResult(text="Because the policy says so.", model="gpt-4o-mini"),
        )


class _FakeRetriever:
    def retrieve(self, query: str, top_k: int) -> list[RetrievedChunk]:
        return [
            RetrievedChunk(
                chunk=Chunk(id="c1", document_id="d1", text="relevant text", index=0),
                score=0.87,
                rank=0,
            )
        ]


def test_chat_returns_answer(client: TestClient) -> None:
    client.app.dependency_overrides[get_chat_service] = _FakeChatService
    try:
        resp = client.post("/api/chat", json={"question": "What is the policy?"})
    finally:
        client.app.dependency_overrides.pop(get_chat_service, None)

    assert resp.status_code == 200
    body = resp.json()
    assert body["answer"] == "Because the policy says so."
    assert body["model"] == "gpt-4o-mini"


def test_search_returns_ranked_chunks(client: TestClient) -> None:
    client.app.dependency_overrides[get_retriever] = _FakeRetriever
    try:
        resp = client.post("/api/search", json={"query": "policy", "top_k": 5})
    finally:
        client.app.dependency_overrides.pop(get_retriever, None)

    assert resp.status_code == 200
    body = resp.json()
    assert body["query"] == "policy"
    assert body["results"][0]["chunk_id"] == "c1"
    assert body["results"][0]["score"] == 0.87
