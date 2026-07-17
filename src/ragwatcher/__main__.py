"""Console entrypoint: ``python -m ragwatcher`` boots the API server.

Kept intentionally thin — all application wiring lives in ``ragwatcher.app``.
"""

from __future__ import annotations

import uvicorn

from ragwatcher.config.settings import get_settings


def main() -> None:
    """Run the ASGI server using host/port from settings."""
    settings = get_settings()
    uvicorn.run(
        "ragwatcher.app:create_app",
        factory=True,
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
        log_level=settings.log_level.lower(),
    )


if __name__ == "__main__":
    main()
