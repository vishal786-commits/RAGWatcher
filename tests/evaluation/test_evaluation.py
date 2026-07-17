"""Evaluation registry + service tests."""

from __future__ import annotations

from ragwatcher.core.types import PipelineContext
from ragwatcher.evaluation.registry import all_evaluators, evaluators_for_layer, list_metrics
from ragwatcher.services.evaluation_service import EvaluationService
from ragwatcher.utils.timing import utcnow


def _context() -> PipelineContext:
    return PipelineContext(request_id="req_1", question="q", created_at=utcnow())


def test_registry_covers_all_layers() -> None:
    metrics = list_metrics()
    assert "faithfulness" in metrics
    assert "context_precision" in metrics
    assert "ragas_faithfulness" in metrics
    assert len(evaluators_for_layer("retrieval")) == 8


def test_placeholder_evaluators_return_neutral_results() -> None:
    for evaluator in all_evaluators():
        result = evaluator.evaluate(_context())
        assert result.metric == evaluator.name
        assert result.detail["status"] == "not_implemented"


def test_evaluation_service_runs_all_metrics() -> None:
    service = EvaluationService()
    results = service.evaluate(_context())
    assert len(results) == len(all_evaluators())
