"""Shared pytest fixtures.

Uses a throwaway SQLite file so tests never touch a developer's real database,
and provides a booted FastAPI ``TestClient``.
"""

from __future__ import annotations

import os
from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


@pytest.fixture(scope="session", autouse=True)
def _configure_test_environment(tmp_path_factory: pytest.TempPathFactory) -> Iterator[None]:
    """Point the app at an isolated temp database before anything imports settings."""
    db_path = tmp_path_factory.mktemp("db") / "test.db"
    os.environ["RAGWATCHER_DATABASE_URL"] = f"sqlite:///{db_path.as_posix()}"
    os.environ["RAGWATCHER_ENVIRONMENT"] = "development"
    os.environ["RAGWATCHER_LOG_FORMAT"] = "json"

    from ragwatcher.config.settings import get_settings
    from ragwatcher.database import engine as engine_mod

    get_settings.cache_clear()
    engine_mod.get_engine.cache_clear()
    engine_mod.get_session_factory.cache_clear()
    yield


@pytest.fixture
def client() -> Iterator[TestClient]:
    """A booted application client (runs startup lifespan, creating tables)."""
    from ragwatcher.app import create_app

    app = create_app()
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def db_session() -> Iterator[Session]:
    """A database session backed by the isolated temp database."""
    from ragwatcher.database.engine import create_all, get_session_factory

    create_all()
    session = get_session_factory()()
    try:
        yield session
    finally:
        session.rollback()
        session.close()
