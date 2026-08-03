from utils.logger import logger

# from ai.llm.gemini_client import generate_content
from ai.llm.groq_client import generate_content

def ask_llm(prompt):

    logger.info("Sending prompt to configured LLM.")

    return generate_content(prompt)