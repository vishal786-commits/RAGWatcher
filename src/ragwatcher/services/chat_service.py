"""ChatService — the user-facing feature that composes the RAG pipeline.

This is the one small feature on top of the platform: it assembles the query-time
components into a :class:`RAGPipeline` and answers a question. Components are
injected (and default to their standard implementations) so the whole pipeline is
swappable and testable.
"""

from __future__ import annotations

from ragwatcher.config.settings import get_settings
from ragwatcher.core.interfaces import Evaluator, Generator, Reranker, Retriever
from ragwatcher.core.pipeline import RAGPipeline
from ragwatcher.core.types import PipelineContext
from ragwatcher.generation.openai_responses import OpenAIResponsesGenerator
from ragwatcher.logging import get_logger
from ragwatcher.prompts.builder import PromptBuilder
from ragwatcher.reranking.noop import NoopReranker


class ChatService:
    """Answers questions by running the RAG pipeline."""

    def __init__(
        self,
        *,
        retriever: Retriever,
        reranker: Reranker | None = None,
        generator: Generator | None = None,
        prompt_builder: PromptBuilder | None = None,
        evaluators: list[Evaluator] | None = None,
    ) -> None:
        settings = get_settings()
        self._pipeline = RAGPipeline(
            retriever=retriever,
            reranker=reranker or NoopReranker(),
            generator=generator or OpenAIResponsesGenerator(),
            prompt_builder=prompt_builder or PromptBuilder(settings.prompt_version),
            evaluators=evaluators,
            top_k=settings.top_k,
            rerank_top_n=settings.rerank_top_n,
            prompt_version=settings.prompt_version,
        )
        self._logger = get_logger(__name__)

    def answer(self, question: str, *, evaluate: bool = False) -> PipelineContext:
        """Answer a question and return the full pipeline trace.

        NOTE: the underlying retrieval/generation components are placeholders in
        this phase, so this currently raises ``NotImplementedYetError`` from the
        first unimplemented stage. The orchestration is production-shaped.
        """
        self._logger.info("chat_answer", question=question)
        return self._pipeline.run(question, evaluate=evaluate)
