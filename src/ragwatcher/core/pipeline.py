"""The RAG pipeline orchestrator (LangGraph implementation).

:class:`RAGPipeline` sequences the query-time stages of the platform:

    retrieve -> rerank -> build context/prompt -> generate -> (evaluate)

The sequencing is compiled into a :class:`langgraph.graph.StateGraph`, but each
node delegates to an injected component that satisfies the relevant
:mod:`ragwatcher.core.interfaces` Protocol, so strategies can be swapped without
touching this orchestration. LangGraph is an internal detail: ``run`` still
returns a framework-agnostic :class:`PipelineContext` capturing the full trace for
observability. The ingestion-time stages (parse -> chunk -> embed -> store) live in
:mod:`ragwatcher.services` and feed the same vector store.
"""

from __future__ import annotations

import operator
from collections.abc import Iterable, Sequence
from typing import Annotated, Any, TypedDict

from ragwatcher.core.interfaces import (
    Evaluator,
    Generator,
    Reranker,
    Retriever,
)
from ragwatcher.core.types import GenerationResult, PipelineContext, RetrievedChunk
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


class PipelineState(TypedDict, total=False):
    """Mutable state threaded through the LangGraph pipeline for a single query."""

    question: str
    evaluate: bool
    retrieved: list[RetrievedChunk]
    reranked: list[RetrievedChunk]
    context_text: str
    prompt: str
    prompt_version: str
    generation: GenerationResult | None
    evaluations: list[Any]
    # Metrics accumulate across nodes via a dict-merge reducer.
    metrics: Annotated[dict[str, Any], operator.or_]


class RAGPipeline:
    """Query-time RAG orchestration compiled as a LangGraph state machine."""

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
        self._graph = self._build_graph()

    def _build_graph(self) -> Any:
        from langgraph.graph import END, StateGraph

        builder = StateGraph(PipelineState)
        builder.add_node("retrieve", self._retrieve_node)
        builder.add_node("rerank", self._rerank_node)
        builder.add_node("build_context", self._build_context_node)
        builder.add_node("generate", self._generate_node)
        builder.add_node("evaluate", self._evaluate_node)

        builder.set_entry_point("retrieve")
        builder.add_edge("retrieve", "rerank")
        builder.add_edge("rerank", "build_context")
        builder.add_edge("build_context", "generate")
        builder.add_conditional_edges(
            "generate",
            lambda state: "evaluate" if state.get("evaluate") else END,
            {"evaluate": "evaluate", END: END},
        )
        builder.add_edge("evaluate", END)
        return builder.compile()

    # --- Nodes -----------------------------------------------------------

    def _retrieve_node(self, state: PipelineState) -> dict[str, Any]:
        with Timer() as timer:
            retrieved = self._retriever.retrieve(state["question"], self._top_k)
        return {"retrieved": retrieved, "metrics": {"retrieval_ms": timer.elapsed_ms}}

    def _rerank_node(self, state: PipelineState) -> dict[str, Any]:
        with Timer() as timer:
            reranked = self._reranker.rerank(
                state["question"], state.get("retrieved", []), self._rerank_top_n
            )
        return {"reranked": reranked, "metrics": {"rerank_ms": timer.elapsed_ms}}

    def _build_context_node(self, state: PipelineState) -> dict[str, Any]:
        context_text = self._context_builder.build(state.get("reranked", []))
        prompt = self._build_prompt(state["question"], context_text)
        return {"context_text": context_text, "prompt": prompt}

    def _generate_node(self, state: PipelineState) -> dict[str, Any]:
        with Timer() as timer:
            generation = self._generator.generate(state.get("prompt", ""))
        return {"generation": generation, "metrics": {"generation_ms": timer.elapsed_ms}}

    def _evaluate_node(self, state: PipelineState) -> dict[str, Any]:
        ctx = self._to_context(state)
        return {"evaluations": [ev.evaluate(ctx) for ev in self._evaluators]}

    # --- Public API ------------------------------------------------------

    def run(self, question: str, *, evaluate: bool = False) -> PipelineContext:
        """Execute the full query pipeline and return the populated context."""
        request_id = new_request_id()
        log = logger.bind(request_id=request_id)
        log.info("pipeline_start", question=question)

        initial: PipelineState = {
            "question": question,
            "evaluate": evaluate,
            "prompt_version": self._prompt_version,
            "metrics": {},
        }
        final: PipelineState = self._graph.invoke(initial)

        ctx = self._to_context(final, request_id=request_id)
        log.info("pipeline_complete", metrics=ctx.metrics)
        return ctx

    # --- Helpers ---------------------------------------------------------

    def _build_prompt(self, question: str, context: str) -> str:
        build = getattr(self._prompt_builder, "build", None)
        if callable(build):
            result: str = build(
                question=question,
                context=context,
                version=self._prompt_version,
            )
            return result
        return ""

    def _to_context(self, state: PipelineState, request_id: str | None = None) -> PipelineContext:
        return PipelineContext(
            request_id=request_id or new_request_id(),
            question=state.get("question", ""),
            created_at=utcnow(),
            retrieved=state.get("retrieved", []),
            reranked=state.get("reranked", []),
            context_text=state.get("context_text", ""),
            prompt=state.get("prompt", ""),
            prompt_version=state.get("prompt_version", self._prompt_version),
            generation=state.get("generation"),
            evaluations=state.get("evaluations", []),
            metrics=state.get("metrics", {}),
        )
