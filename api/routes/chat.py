from fastapi import APIRouter

from ai.chat.chatbot import ask_database

from api.models import (
    ChatRequest,
    ChatResponse
)

from api.mapper import ResponseMapper

from api.services import ChatService

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post("", response_model=ChatResponse)
def chat(request: ChatRequest):

    return ChatService.process(
        question=request.question,
        conversation_id=request.conversation_id
    )