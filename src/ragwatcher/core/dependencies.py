"""Dependency-injection providers for the API layer.

These functions are used with FastAPI's ``Depends`` to construct services with
their collaborators wired in. Keeping construction here (rather than inside
routes) means strategies can be swapped in one place and overridden in tests via
``app.dependency_overrides``.
"""

from __future__ import annotations

from ragwatcher.config.settings import Settings, get_settings
from ragwatcher.embeddings.openai_provider import OpenAIEmbeddingProvider
from ragwatcher.reranking.noop import NoopReranker
from ragwatcher.retrieval.dense import DenseRetriever
from ragwatcher.services.analytics_service import AnalyticsService
from ragwatcher.services.chat_service import ChatService
from ragwatcher.services.chunk_service import ChunkService
from ragwatcher.services.document_parser import DocumentParser
from ragwatcher.services.embedding_service import EmbeddingService
from ragwatcher.services.evaluation_service import EvaluationService
from ragwatcher.services.experiment_service import ExperimentService
from ragwatcher.services.generation_service import GenerationService
from ragwatcher.services.ingestion_service import IngestionService
from ragwatcher.services.monitoring_service import MonitoringService
from ragwatcher.services.pinecone_service import PineconeService


def settings_dependency() -> Settings:
    """Provide application settings."""
    return get_settings()


def get_document_parser() -> DocumentParser:
    """Provide a :class:`DocumentParser`."""
    return DocumentParser()


def get_chunk_service() -> ChunkService:
    """Provide a :class:`ChunkService`."""
    return ChunkService()


def get_embedding_service() -> EmbeddingService:
    """Provide an :class:`EmbeddingService`."""
    return EmbeddingService()


def get_pinecone_service() -> PineconeService:
    """Provide a :class:`PineconeService` (vector store)."""
    return PineconeService()


def get_retriever() -> DenseRetriever:
    """Provide a :class:`DenseRetriever` sharing one embedding provider."""
    embedder = OpenAIEmbeddingProvider()
    return DenseRetriever(embedder=embedder, vector_store=PineconeService(embeddings=embedder))


def get_ingestion_service() -> IngestionService:
    """Provide an :class:`IngestionService`."""
    return IngestionService()


def get_generation_service() -> GenerationService:
    """Provide a :class:`GenerationService`."""
    return GenerationService()


def get_evaluation_service() -> EvaluationService:
    """Provide an :class:`EvaluationService`."""
    return EvaluationService()


def get_monitoring_service() -> MonitoringService:
    """Provide a :class:`MonitoringService`."""
    return MonitoringService()


def get_analytics_service() -> AnalyticsService:
    """Provide an :class:`AnalyticsService`."""
    return AnalyticsService()


def get_experiment_service() -> ExperimentService:
    """Provide an :class:`ExperimentService`."""
    return ExperimentService()


def get_chat_service() -> ChatService:
    """Provide a fully-wired :class:`ChatService`."""
    return ChatService(retriever=get_retriever(), reranker=NoopReranker())
