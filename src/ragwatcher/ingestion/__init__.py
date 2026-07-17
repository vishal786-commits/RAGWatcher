"""Ingestion — discover and parse source documents into clean text."""

from __future__ import annotations

from ragwatcher.ingestion.loader import DocumentLoader
from ragwatcher.ingestion.parser import BaseParser, PdfParser

__all__ = ["BaseParser", "DocumentLoader", "PdfParser"]
