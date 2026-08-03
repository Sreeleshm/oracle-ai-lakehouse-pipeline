from groq import Groq
from utils.logger import logger
from config.groq_config import GROQ_API_KEY, MODEL
from ai.exceptions import (
    LLMException
)

# Initialize the Groq client
client = Groq(
    api_key=GROQ_API_KEY
)

def generate_content(prompt):
    logger.info("========== Groq API Call Started ==========")

    try:
        logger.info(f"Using Groq Model: {MODEL}")

        # Groq uses the chat completions endpoint structure
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "user", 
                    "content": prompt
                }
            ],
            temperature=0.1  # Low temperature is best for SQL generation
        )

        logger.info("Groq response generated successfully.")
        logger.info("========== Groq API Call Finished ==========")

        # Extracting the text is slightly different in Groq than Gemini
        return response.choices[0].message.content.strip()

    except Exception as error:

        logger.exception(error)

        raise LLMException(
            "Failed to communicate with Groq."
        ) from error