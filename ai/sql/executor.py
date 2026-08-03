import pandas as pd

from utils.logger import logger

from ai.database.connection import get_connection

from ai.exceptions import (
    DatabaseException
)


def execute_sql(sql):

    logger.info("========== AI SQL Execution Started ==========")

    connection = None

    try:

        logger.info("Opening Oracle database connection.")

        connection = get_connection()

        logger.info("Executing SQL query.")

        dataframe = pd.read_sql(sql, connection)

        logger.info(
            f"Query executed successfully. Rows returned: {len(dataframe)}"
        )

        logger.info("========== AI SQL Execution Finished ==========")

        return dataframe

    except Exception as error:

        logger.exception(error)

        raise DatabaseException(
            "Failed to execute SQL query."
        ) from error

    finally:

        if connection:

            connection.close()

            logger.info("Oracle database connection closed.")
