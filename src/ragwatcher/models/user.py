"""User model — reserved for future authentication (unused in this phase)."""

from __future__ import annotations

from sqlalchemy import Boolean, String
from sqlalchemy.orm import Mapped, mapped_column

from ragwatcher.database.base import Base, TimestampMixin
from ragwatcher.utils.ids import new_id


class User(Base, TimestampMixin):
    """A platform user. Authentication is not enabled yet; this model exists so
    request logs, evaluations and experiments can be attributed later without a
    schema migration."""

    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=new_id)
    email: Mapped[str] = mapped_column(String(320), unique=True, index=True)
    display_name: Mapped[str | None] = mapped_column(String(256))
    role: Mapped[str] = mapped_column(String(32), default="member")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
