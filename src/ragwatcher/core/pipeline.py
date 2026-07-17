"""The RAG pipeline orchestrator.

:class:`RAGPipeline` sequences the query-time stages of the platform:

    retrieve -> rerank -> build context -> build prompt -> generate -> evaluate

Each stage is delegated to an injected component that satisfies the relevant
:mod:`ragwatcher.core.interfaces` Protocol, so strategies can be swapped without
touching this orchestration. The ingestion-time stages (parse -> chunk -> embed
-> store) live in :mod:`ragwatcher.services` and feed the same vector store.

Component bodies are still stubs in this phase; ``run`` wires them together so
the full trace is captured in a :class:`PipelineContext` for observability.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence

from ragwatcher.core.interfaces import (
    Evaluator,
    Generator,
    Reranker,
    Retriever,
)
from ragwatcher.core.types import PipelineContext, RetrievedChunk
from ragwatcher.logging import get_logger
from ragwatcher.utils.ids import new_request_id
from ragwatcher.utils.timing import Timer, utcnow

logger = get_logger(__name__)


class ContextBuilder:
    """Assembles retrieved chunks into a single context string for the prompt."""

    def __init__(self, separator: str = "\n\n---\n\n") -> None:
        self._separator = separator

    def build(self, chunks: Sequence[RetrievedChunk]) -> str:
        """Concatenate chunk texts in rank order into a context block."""
        return self._separator.join(rc.chunk.text for rc in chunks)


class RAGPipeline:
    """Query-time RAG orchestration over injected, interface-typed components."""

    def __init__(
        self,
        *,
        retriever: Retriever,
        reranker: Reranker,
        generator: Generator,
        prompt_builder: object,
        context_builder: ContextBuilder | None = None,
        evaluators: Iterable[Evaluator] | None = None,
        top_k: int = 5,
        rerank_top_n: int = 3,
        prompt_version: str = "v1",
    ) -> None:
        self._retriever = retriever
        self._reranker = reranker
        self._generator = generator
        self._prompt_builder = prompt_builder
        self._context_builder = context_builder or ContextBuilder()
        self._evaluators = list(evaluators or [])
        self._top_k = top_k
        self._rerank_top_n = rerank_top_n
        self._prompt_version = prompt_version

    def run(self, question: str, *, evaluate: bool = False) -> PipelineContext:
        """Execute the full query pipeline and return the populated context.

        NOTE: underlying components are placeholder stubs in this phase, so a real
        invocation will raise ``NotImplementedYetError`` from the first stage.
        The orchestration below is the production shape it will take.
        """
        ctx = PipelineContext(
            request_id=new_request_id(),
            question=question,
            created_at=utcnow(),
            prompt_version=self._prompt_version,
        )
        log = logger.bind(request_id=ctx.request_id)
        log.info("pipeline_start", question=question)

        with Timer() as retrieve_timer:
            ctx.retrieved = self._retriever.retrieve(question, self._top_k)
        ctx.metrics["retrieval_ms"] = retrieve_timer.elapsed_ms

        with Timer() as rerank_timer:
            ctx.reranked = self._reranker.rerank(question, ctx.retrieved, self._rerank_top_n)
        ctx.metrics["rerank_ms"] = rerank_timer.elapsed_ms

        ctx.context_text = self._context_builder.build(ctx.reranked)
        ctx.prompt = self._build_prompt(ctx)

        with Timer() as gen_timer:
            ctx.generation = self._generator.generate(ctx.prompt)
        ctx.metrics["generation_ms"] = gen_timer.elapsed_ms

        if evaluate:
            self._run_evaluators(ctx)

        log.info("pipeline_complete", metrics=ctx.metrics)
        return ctx

    def _build_prompt(self, ctx: PipelineContext) -> str:
        build = getattr(self._prompt_builder, "build", None)
        if callable(build):
            result: str = build(
                question=ctx.question,
                context=ctx.context_text,
                version=ctx.prompt_version,
            )
            return result
        return ""

    def _run_evaluators(self, ctx: PipelineContext) -> None:
        for evaluator in self._evaluators:
            ctx.evaluations.append(evaluator.evaluate(ctx))
