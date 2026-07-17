"""PromptVersion model — versioned prompt templates for experiment tracking."""

from __future__ import annotations

from typing import Any

from sqlalchemy import JSON, Boolean, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from ragwatcher.database.base import Base, TimestampMixin
from ragwatcher.utils.ids import new_id


class PromptVersion(Base, TimestampMixin):
    """A named, versioned prompt template so prompt changes are trackable."""

    __tablename__ = "prompt_versions"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=new_id)
    version: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(128))
    system_prompt: Mapped[str] = mapped_column(Text, default="")
    template: Mapped[str] = mapped_column(Text, default="")
    is_active: Mapped[bool] = mapped_column(Boolean, default=False)
    prompt_metadata: Mapped[dict[str, Any]] = mapped_column(JSON, default=dict)
