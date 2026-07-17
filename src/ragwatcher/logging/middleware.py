"""ASGI middleware that binds a request-scoped context and logs latency.

Each request is assigned a ``request_id`` (honouring an inbound
``X-Request-ID`` header when present) which is bound to structlog's contextvars
so every downstream log line is correlatable. Latency is measured and emitted on
completion, and the id is echoed back on the response.
"""

from __future__ import annotations

import time

import structlog
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from ragwatcher.logging.config import get_logger
from ragwatcher.utils.ids import new_request_id

_REQUEST_ID_HEADER = b"x-request-id"


class RequestContextMiddleware:
    """Bind ``request_id`` + emit structured access logs for each HTTP request."""

    def __init__(self, app: ASGIApp) -> None:
        self.app = app
        self._logger = get_logger("ragwatcher.access")

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        request_id = _extract_request_id(scope) or new_request_id()
        structlog.contextvars.clear_contextvars()
        structlog.contextvars.bind_contextvars(request_id=request_id)

        started = time.perf_counter()
        status_code = 500

        async def send_wrapper(message: Message) -> None:
            nonlocal status_code
            if message["type"] == "http.response.start":
                status_code = message["status"]
                headers = message.setdefault("headers", [])
                headers.append((_REQUEST_ID_HEADER, request_id.encode()))
            await send(message)

        try:
            await self.app(scope, receive, send_wrapper)
        finally:
            elapsed_ms = (time.perf_counter() - started) * 1000
            self._logger.info(
                "http_request",
                method=scope.get("method"),
                path=scope.get("path"),
                status_code=status_code,
                latency_ms=round(elapsed_ms, 2),
            )
            structlog.contextvars.clear_contextvars()


def _extract_request_id(scope: Scope) -> str | None:
    for name, value in scope.get("headers", []):
        if name == _REQUEST_ID_HEADER:
            return bytes(value).decode()
    return None
