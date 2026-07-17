"""Chat endpoint — answer a question via the RAG pipeline."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends

from ragwatcher.core.dependencies import get_chat_service
from ragwatcher.schemas.chat import ChatRequest, ChatResponse
from ragwatcher.services.chat_service import ChatService

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("", response_model=ChatResponse, summary="Ask a question")
def chat(
    payload: ChatRequest,
    service: Annotated[ChatService, Depends(get_chat_service)],
) -> ChatResponse:
    """Answer a question over the knowledge base.

    TODO: map the pipeline result to :class:`ChatResponse`. Underlying components
    are placeholders, so this currently returns HTTP 501 from the pipeline.
    """
    context = service.answer(payload.question, evaluate=payload.evaluate)
    generation = context.generation
    assert generation is not None  # pragma: no cover - unreachable until implemented
    return ChatResponse(
        request_id=context.request_id,
        question=context.question,
        answer=generation.text,
        model=generation.model,
        latency_ms=generation.latency_ms,
        cost_usd=generation.cost_usd,
        total_tokens=generation.total_tokens,
    )
