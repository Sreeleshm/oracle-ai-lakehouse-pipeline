from google import genai

from utils.logger import logger

from config.gemini_config import API_KEY, MODEL

from ai.exceptions import (
    LLMException
)


client = genai.Client(
    api_key=API_KEY
)

# client = Groq()

def generate_content(prompt):

    logger.info("========== Gemini API Call Started ==========")

    try:

        logger.info(f"Using Gemini Model: {MODEL}")

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        logger.info("Gemini response generated successfully.")

        logger.info("========== Gemini API Call Finished ==========")

        return response.text.strip()

    except Exception as error:

        logger.exception(error)

        raise LLMException(
            "Failed to communicate with Gemini."
        ) from error
