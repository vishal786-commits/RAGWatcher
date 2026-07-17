"""In-code registry of versioned prompt templates.

Templates are deliberately generic ("knowledge base" / "provided context") so the
platform is domain-agnostic and carries no organisation-specific branding.
Persisted prompt versions live in :class:`ragwatcher.models.PromptVersion`; this
registry provides sensible in-code defaults.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class PromptTemplate:
    """A named, versioned prompt template."""

    version: str
    system_prompt: str
    template: str

    def render(self, *, question: str, context: str) -> str:
        """Fill the template with the retrieved context and user question."""
        return self.template.format(context=context, question=question)


_V1 = PromptTemplate(
    version="v1",
    system_prompt=(
        "You are a precise enterprise knowledge assistant. Answer strictly from "
        "the provided context. If the answer is not in the context, say you don't "
        "know. Cite the sources you used."
    ),
    template=(
        "Use the following context to answer the question.\n\n"
        "Context:\n{context}\n\n"
        "Question: {question}\n\n"
        "Answer:"
    ),
)

_REGISTRY: dict[str, PromptTemplate] = {_V1.version: _V1}


def get_template(version: str) -> PromptTemplate:
    """Return the template for ``version``, falling back to ``v1``."""
    return _REGISTRY.get(version, _V1)


def list_versions() -> list[str]:
    """Return all registered prompt versions."""
    return sorted(_REGISTRY)
