from utils.logger import logger


def build_answer_prompt(question, dataframe):

    logger.info("========== Building Answer Prompt Started ==========")

    if dataframe.empty:

        logger.info("Query returned no records.")

        return f"""
You are a business analyst.

The user asked:

{question}

The SQL query returned no records.

Respond politely and explain that no matching data was found.
"""

    MAX_ROWS = 20

    if len(dataframe) > MAX_ROWS:

        sample = dataframe.head(MAX_ROWS)

        data_text = sample.to_markdown(index=False)

        row_message = (
            f"The query returned {len(dataframe)} rows. "
            f"Only the first {MAX_ROWS} rows are shown below."
        )

    else:

        data_text = dataframe.to_markdown(index=False)

        row_message = (
            f"The query returned {len(dataframe)} rows."
        )

    prompt = f"""
You are an experienced Oracle ERP business analyst.

Answer the user's question using ONLY the supplied data.

User Question:
{question}

Returned Data:
{data_text}

{row_message}

Instructions:

1. Answer professionally.

2. Do not invent information.

3. If the user asked for a count, answer with the count.

4. If the user asked for a person, customer, supplier, invoice or similar,
identify the correct record.

5. If the result is a list, summarize the important observations.

6. Keep the answer under 150 words.

7. Do not mention SQL.

8. Do not mention that you are an AI.

9. Never create visualisation, even if the user asked to create one.
"""

    logger.info("Answer prompt built successfully.")

    logger.info("========== Building Answer Prompt Finished ==========")

    return prompt
