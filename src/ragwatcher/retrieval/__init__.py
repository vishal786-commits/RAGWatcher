"""Retrieval — fetch the most relevant chunks for a query."""

from __future__ import annotations

from ragwatcher.retrieval.base import BaseRetriever
from ragwatcher.retrieval.dense import DenseRetriever
from ragwatcher.retrieval.hybrid import HybridRetriever

__all__ = ["BaseRetriever", "DenseRetriever", "HybridRetriever"]
