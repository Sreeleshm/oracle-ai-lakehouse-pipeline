from datetime import datetime
from uuid import uuid4

from ai.conversation.session import ConversationSession


class ConversationManager:

    def __init__(self):

        self.sessions = {}

    def create_session(self):

        conversation_id = f"CONV-{uuid4().hex[:8].upper()}"

        session = ConversationSession(

            conversation_id=conversation_id,

            created_at=datetime.now(),

            updated_at=datetime.now()

        )

        self.sessions[conversation_id] = session

        return session

    def get_session(self, conversation_id):

        return self.sessions.get(conversation_id)
    
    def get_or_create_session(self, conversation_id=None):

        if conversation_id:

            session = self.get_session(conversation_id)

            if session:

                return session

        return self.create_session()

    def delete_session(self, conversation_id):

        self.sessions.pop(conversation_id, None)

    def clear(self):

        self.sessions.clear()