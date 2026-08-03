from typing import List

from ai.conversation.session import ConversationSession
from ai.conversation.message import ConversationMessage


class ConversationMemory:
    """
    Builds conversation context that will be sent to the LLM.
    """

    def __init__(self, max_messages: int = 10):
        self.max_messages = max_messages

    def build_context(self, session: ConversationSession) -> str:
        """
        Build a formatted conversation history.

        Returns
        -------
        str
            Formatted conversation context.
        """

        if not session.history:
            return ""

        recent_messages: List[ConversationMessage] = (
            session.history[-self.max_messages:]
        )

        lines = []

        lines.append("Previous Conversation:")
        lines.append("")

        for message in recent_messages:

            role = (
                "User"
                if message.role.lower() == "user"
                else "Assistant"
            )

            lines.append(f"{role}: {message.content}")

        lines.append("")

        if session.last_sql:

            lines.append("Previous SQL:")

            lines.append(session.last_sql)

            lines.append("")

        return "\n".join(lines)