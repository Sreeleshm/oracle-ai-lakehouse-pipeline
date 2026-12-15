from utils.logger import logger


def build_answer_prompt(question, dataframe):
    """
    Builds the prompt used by the LLM to generate
    business insights from the SQL result.
    """

    logger.info("========== Building Answer Prompt Started ==========")

    if dataframe.empty:

        logger.info("Query returned no records.")

        return f"""
You are an experienced Oracle ERP Business Analyst.

The user asked:

{question}

The SQL query returned no records.

Instructions:

1. Politely explain that no matching data was found.

2. Suggest the user rephrase the question.

3. Do not mention SQL.

4. Do not mention databases.

5. Do not mention AI.

6. Keep the response under 50 words.
"""

    MAX_ROWS = 20

    if len(dataframe) > MAX_ROWS:

        sample = dataframe.head(MAX_ROWS)

        data_text = sample.to_json(
            orient="records",
            indent=2
        )

        row_message = (
            f"The query returned {len(dataframe)} rows. "
            f"Only the first {MAX_ROWS} rows are included below."
        )

    else:

        data_text = dataframe.to_json(
            orient="records",
            indent=2
        )

        row_message = (
            f"The query returned {len(dataframe)} rows."
        )

    prompt = f"""
You are an experienced Oracle ERP Business Analyst.

The user asked:

{question}

Below is a JSON representation of the SQL result.

{data_text}

{row_message}

The application will automatically display:

- the complete result table

- charts

- SQL query

- totals

Your responsibility is ONLY to provide business insights.

Strict Instructions:

1. Never reproduce the data.

2. Never create Markdown tables.

3. Never repeat every row.

4. Never copy the JSON.

5. Do not explain SQL.

6. Focus on trends.

7. Focus on comparisons.

8. Focus on anomalies.

9. Focus on business insights.

10. Mention important records only if necessary.

11. If only one record exists, briefly explain its business significance.

12. If multiple records exist, summarize the overall pattern.

13. If numeric values exist, describe the trend instead of repeating the numbers.

14. Keep the answer between 50 and 120 words.

15. Use short paragraphs or bullet points.

16. Do not mention Oracle.

17. Do not mention AI.

18. Return ONLY the narrative explanation.

Do not generate a table.
"""

    logger.info("Answer prompt built successfully.")

    logger.info("========== Building Answer Prompt Finished ==========")

    return prompt
