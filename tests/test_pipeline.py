"""LangGraph pipeline orchestration tests (no network)."""

from __future__ import annotations

from ragwatcher.core.pipeline import RAGPipeline
from ragwatcher.core.types import Chunk, GenerationResult, RetrievedChunk
from ragwatcher.prompts.builder import PromptBuilder
from ragwatcher.reranking.noop import NoopReranker


class _FakeRetriever:
    def retrieve(self, query: str, top_k: int) -> list[RetrievedChunk]:
        return [
            RetrievedChunk(
                chunk=Chunk(id=f"c{i}", document_id="d1", text=f"context {i}", index=i),
                score=1.0 - i / 10,
                rank=i,
            )
            for i in range(top_k)
        ]


class _FakeGenerator:
    def __init__(self) -> None:
        self.seen_prompt: str | None = None

    def generate(self, prompt: str) -> GenerationResult:
        self.seen_prompt = prompt
        return GenerationResult(text="final answer", model="gpt-4o-mini")


class _RecordingEvaluator:
    @property
    def name(self) -> str:
        return "recording"

    def evaluate(self, context: object) -> object:
        from ragwatcher.core.types import EvaluationResult

        return EvaluationResult(metric="recording", score=1.0)


def _pipeline(generator: _FakeGenerator, *, evaluators: list[object] | None = None) -> RAGPipeline:
    return RAGPipeline(
        retriever=_FakeRetriever(),
        reranker=NoopReranker(),
        generator=generator,
        prompt_builder=PromptBuilder("v1"),
        evaluators=evaluators or [],
        top_k=4,
        rerank_top_n=2,
    )


def test_pipeline_runs_all_stages() -> None:
    generator = _FakeGenerator()
    ctx = _pipeline(generator).run("What is the policy?")

    assert len(ctx.retrieved) == 4
    assert len(ctx.reranked) == 2  # truncated by rerank_top_n
    assert ctx.generation is not None
    assert ctx.generation.text == "final answer"
    # The prompt seen by the generator contains the retrieved context and question.
    assert generator.seen_prompt is not None
    assert "context 0" in generator.seen_prompt
    assert "What is the policy?" in generator.seen_prompt
    # Timing metrics accumulate across nodes.
    assert {"retrieval_ms", "rerank_ms", "generation_ms"} <= set(ctx.metrics)


def test_pipeline_runs_evaluators_only_when_requested() -> None:
    generator = _FakeGenerator()
    pipeline = _pipeline(generator, evaluators=[_RecordingEvaluator()])

    assert pipeline.run("q", evaluate=False).evaluations == []
    assert len(pipeline.run("q", evaluate=True).evaluations) == 1
