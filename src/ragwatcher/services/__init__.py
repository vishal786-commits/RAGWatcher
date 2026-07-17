"""Application service layer.

Services orchestrate pipeline components (``ragwatcher.retrieval`` etc.) and
repositories to fulfil use cases. They are the unit the API depends on.

The retriever/reranker/prompt-builder *strategies* live in their own pipeline
packages (:mod:`ragwatcher.retrieval`, :mod:`ragwatcher.reranking`,
:mod:`ragwatcher.prompts`) and are re-exported here so the service surface named
in the architecture is discoverable from one place.
"""

from __future__ import annotations

from ragwatcher.prompts.builder import PromptBuilder
from ragwatcher.reranking.noop import NoopReranker as Reranker
from ragwatcher.retrieval.dense import DenseRetriever as Retriever
from ragwatcher.retrieval.hybrid import HybridRetriever
from ragwatcher.services.analytics_service import AnalyticsService
from ragwatcher.services.benchmark_service import BenchmarkService
from ragwatcher.services.chat_service import ChatService
from ragwatcher.services.chunk_service import ChunkService
from ragwatcher.services.document_parser import DocumentParser
from ragwatcher.services.embedding_service import EmbeddingService
from ragwatcher.services.evaluation_service import EvaluationService
from ragwatcher.services.experiment_service import ExperimentService
from ragwatcher.services.generation_service import GenerationService
from ragwatcher.services.monitoring_service import MonitoringService
from ragwatcher.services.pinecone_service import PineconeService

__all__ = [
    "AnalyticsService",
    "BenchmarkService",
    "ChatService",
    "ChunkService",
    "DocumentParser",
    "EmbeddingService",
    "EvaluationService",
    "ExperimentService",
    "GenerationService",
    "HybridRetriever",
    "MonitoringService",
    "PineconeService",
    "PromptBuilder",
    "Reranker",
    "Retriever",
]
