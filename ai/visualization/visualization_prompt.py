from utils.logger import logger


def build_visualization_prompt(question):

    logger.info("Building visualization metadata prompt.")

    prompt = f"""
You are an expert Business Intelligence analyst.

Your task is to generate visualization metadata for a business dashboard.

User Question:
{question}

Return ONLY a valid JSON object.

Do not include markdown.
Do not use code fences.
Do not provide explanations.
Do not add any text before or after the JSON.

Rules:

1. Generate a concise business-friendly chart title.
2. The title should contain between 3 and 6 words.
3. Remove conversational words such as:
   - show
   - display
   - explain
   - please
   - chart
   - graph
   - visualize
   - using
4. Keep the important business entities.
5. If the question asks for Top N, include "Top N" in the title.
6. Generate a clean file name using:
   - lowercase
   - underscore separated
   - no spaces
   - no special characters
   - do NOT include ".html"

Return JSON in exactly this format:

{{
    "title": "Top 5 Most Expensive Parts",
    "file_name": "top_5_most_expensive_parts",
    "description": "Displays the five most expensive parts."
}}

Return ONLY the JSON.
"""

    logger.info("Visualization prompt built successfully.")

    return prompt