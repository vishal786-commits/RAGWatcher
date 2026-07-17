"""Layer 9 — Human evaluation.

Data structures for manual reviewer ratings. Persistence and API wiring come
later; these value objects define the shape of a human review.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

from ragwatcher.utils.timing import utcnow


@dataclass(frozen=True, slots=True)
class HumanRating:
    """A single reviewer's assessment of a request/answer.

    Scores are on a 1-5 scale (0 = unrated).
    """

    request_id: str
    reviewer: str
    correctness: int = 0
    usefulness: int = 0
    readability: int = 0
    groundedness: int = 0
    comments: str = ""
    created_at: datetime = field(default_factory=utcnow)

    @property
    def average(self) -> float:
        """Mean of the rated (non-zero) dimensions."""
        scores = [
            s
            for s in (self.correctness, self.usefulness, self.readability, self.groundedness)
            if s > 0
        ]
        return sum(scores) / len(scores) if scores else 0.0
