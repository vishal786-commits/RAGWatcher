"""Timing helpers used for latency instrumentation across pipeline stages."""

from __future__ import annotations

import time
from datetime import UTC, datetime
from types import TracebackType


def utcnow() -> datetime:
    """Return a timezone-aware UTC timestamp."""
    return datetime.now(UTC)


class Timer:
    """Context manager that measures wall-clock elapsed time in milliseconds.

    Example::

        with Timer() as t:
            do_work()
        logger.info("done", latency_ms=t.elapsed_ms)
    """

    def __init__(self) -> None:
        self._start: float = 0.0
        self._end: float | None = None

    def __enter__(self) -> Timer:
        self._start = time.perf_counter()
        self._end = None
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        self._end = time.perf_counter()

    @property
    def elapsed_ms(self) -> float:
        """Elapsed milliseconds (live if still running)."""
        end = self._end if self._end is not None else time.perf_counter()
        return (end - self._start) * 1000
