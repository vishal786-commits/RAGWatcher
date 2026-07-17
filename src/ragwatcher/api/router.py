"""Aggregate every resource router under a single ``/api`` router.

The health router is mounted at the top level (``/health``) as well, so probes
don't need the ``/api`` prefix — see :mod:`ragwatcher.app`.
"""

from __future__ import annotations

from fastapi import APIRouter

from ragwatcher.api.routes import (
    analytics,
    benchmark,
    chat,
    documents,
    evaluation,
    experiments,
    monitoring,
    search,
    upload,
)

api_router = APIRouter(prefix="/api")
api_router.include_router(chat.router)
api_router.include_router(upload.router)
api_router.include_router(documents.router)
api_router.include_router(search.router)
api_router.include_router(evaluation.router)
api_router.include_router(monitoring.router)
api_router.include_router(analytics.router)
api_router.include_router(benchmark.router)
api_router.include_router(experiments.router)
