from fastapi import APIRouter

from ai.chat.chatbot import ask_database

from api.models import (
    ChatRequest,
    ChatResponse
)

from api.mapper import ResponseMapper

from api.services import ChatService

router = APIRouter(
    prefix="/api/v1/chat",
    tags=["Chat"]
)


@router.post("", response_model=ChatResponse)
def chat(request: ChatRequest):

    return ChatService.process(
        question=request.question,
        conversation_id=request.conversation_id,
        suggest_title=request.suggest_title,
        prior_turns=request.prior_turns
    )
