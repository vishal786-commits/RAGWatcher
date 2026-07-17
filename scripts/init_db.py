"""Create all database tables (development / first-run helper).

Usage::

    uv run python scripts/init_db.py

Use Alembic migrations for production schema management (see roadmap).
"""

from __future__ import annotations

from ragwatcher.database.engine import create_all
from ragwatcher.logging import get_logger

logger = get_logger("scripts.init_db")


def main() -> None:
    create_all()
    logger.info("database_initialised")
    print("Database tables created.")


if __name__ == "__main__":
    main()
