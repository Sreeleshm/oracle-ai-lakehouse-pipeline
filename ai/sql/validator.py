import re

from utils.logger import logger

from ai.exceptions import (
    SQLException
)


BLOCKED_KEYWORDS = [
    "INSERT",
    "UPDATE",
    "DELETE",
    "DROP",
    "ALTER",
    "TRUNCATE",
    "MERGE",
    "CREATE",
    "EXEC",
    "EXECUTE",
    "CALL",
    "BEGIN",
    "DECLARE"
]

class UnanswerableQuestion(SQLException):
    """The SQL generator could not answer from the available schema."""


def validate_sql(sql):

    logger.info("========== AI SQL Validation Started ==========")

    try:

        if not sql:

            logger.error("Empty SQL received from LLM.")

            raise ValueError(
                "Empty SQL received from LLM."
            )

        clean_sql = sql.strip()

        if clean_sql.startswith("```"):

            clean_sql = clean_sql.replace(
                "```sql",
                ""
            )

            clean_sql = clean_sql.replace(
                "```",
                ""
            )

            clean_sql = clean_sql.strip()

        if clean_sql == "CANNOT_ANSWER":
            raise UnanswerableQuestion("The AI could not generate SQL.")

        sql_upper = clean_sql.upper()

        if not (
            sql_upper.startswith("SELECT")
            or
            sql_upper.startswith("WITH")
        ):

            logger.error(
                "Only SELECT statements are allowed."
            )

            raise ValueError(
                "Only SELECT statements are allowed."
            )

        for keyword in BLOCKED_KEYWORDS:

            if re.search(
                rf"\b{keyword}\b",
                sql_upper
            ):

                logger.error(
                    f"Blocked SQL keyword detected: {keyword}"
                )

                raise ValueError(
                    f"Blocked SQL keyword detected: {keyword}"
                )

        logger.info("SQL validation successful.")

        logger.info("========== AI SQL Validation Finished ==========")

        return clean_sql

    except UnanswerableQuestion:
        raise
    except Exception as error:

        logger.exception(error)

        raise SQLException(
            "Failed to validate SQL."
        ) from error
