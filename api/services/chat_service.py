from ai.chat.chatbot import ask_database

from api.mapper import ResponseMapper
from ai.conversation.title import conversation_title

class ChatService:

    @staticmethod
    def process(question, conversation_id, suggest_title=False, prior_turns=None):

        ai_response = ask_database(
            question=question,
            conversation_id=conversation_id,
            prior_turns=prior_turns
        )

        response = ResponseMapper.map(ai_response)
        if suggest_title and response.status == "SUCCESS":
            response.conversation_title = conversation_title(question, response.answer)
        return response
