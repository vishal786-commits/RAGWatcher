"""Prompt-version repository."""

from __future__ import annotations

from sqlalchemy import select

from ragwatcher.models.prompt_version import PromptVersion
from ragwatcher.repositories.base import Repository


class PromptVersionRepository(Repository[PromptVersion]):
    """Persistence for :class:`PromptVersion` rows."""

    model = PromptVersion

    def get_by_version(self, version: str) -> PromptVersion | None:
        """Return a prompt template by version string."""
        stmt = select(PromptVersion).where(PromptVersion.version == version)
        return self.session.scalars(stmt).first()
