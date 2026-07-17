"""Identifier helpers."""

from __future__ import annotations

import uuid


def new_id() -> str:
    """Return a random UUID4 hex string."""
    return uuid.uuid4().hex


def new_request_id() -> str:
    """Return a short, human-scannable request identifier."""
    return f"req_{uuid.uuid4().hex[:16]}"
