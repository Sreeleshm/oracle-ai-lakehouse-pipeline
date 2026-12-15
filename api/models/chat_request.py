from typing import Optional

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """
    Incoming request from the client.
    """

    question: str = Field(
        ...,
        description="Natural language question from the user."
    )

    conversation_id: Optional[str] = Field(
        default=None,
        description="Existing conversation ID. Leave empty to start a new conversation."
    )

    suggest_title: bool = False
    prior_turns: Optional[str] = Field(default=None, max_length=24000)
