"""Generic, typed CRUD repository shared by all concrete repositories."""

from __future__ import annotations

from typing import Any

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ragwatcher.database.base import Base


class Repository[ModelT: Base]:
    """CRUD operations for a single ORM model, parameterised by model type.

    Concrete repositories subclass this and set :attr:`model`. Business logic
    depends on these repositories rather than on the ``Session`` directly.
    """

    model: type[ModelT]

    def __init__(self, session: Session) -> None:
        self.session = session

    def get(self, entity_id: str) -> ModelT | None:
        """Return the entity by primary key, or ``None``."""
        return self.session.get(self.model, entity_id)

    def list(self, *, limit: int = 100, offset: int = 0) -> list[ModelT]:
        """Return a page of entities, most recent first when supported."""
        stmt = select(self.model).limit(limit).offset(offset)
        return list(self.session.scalars(stmt).all())

    def count(self) -> int:
        """Return the total number of rows."""
        stmt = select(func.count()).select_from(self.model)
        return int(self.session.scalar(stmt) or 0)

    def add(self, entity: ModelT) -> ModelT:
        """Persist a new entity (flushed, not committed)."""
        self.session.add(entity)
        self.session.flush()
        return entity

    def create(self, **values: Any) -> ModelT:
        """Construct, persist and return a new entity."""
        return self.add(self.model(**values))

    def delete(self, entity: ModelT) -> None:
        """Delete an entity."""
        self.session.delete(entity)
        self.session.flush()
