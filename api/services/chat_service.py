from ai.chat.chatbot import ask_database

from api.mapper import ResponseMapper

class ChatService:

    @staticmethod
    def process(question, conversation_id):

        ai_response = ask_database(
            question=question,
            conversation_id=conversation_id
        )

        return ResponseMapper.map(ai_response)