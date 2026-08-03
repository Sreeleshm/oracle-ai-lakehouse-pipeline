import oracledb

from utils.logger import logger

from config.ai_database_config import (
    USERNAME,
    PASSWORD,
    TNS_ALIAS,
    WALLET_LOCATION,
    WALLET_PASSWORD
)

from ai.exceptions import (
    DatabaseException
)



def get_connection():

    try:

        logger.info("Opening Oracle database connection...")

        connection = oracledb.connect(
            user=USERNAME,
            password=PASSWORD,
            dsn=TNS_ALIAS,
            config_dir=WALLET_LOCATION,
            wallet_location=WALLET_LOCATION,
            wallet_password=WALLET_PASSWORD
        )

        logger.info("Oracle database connection established successfully.")

        return connection

    except Exception as error:

        logger.exception(
            f"Failed to establish Oracle database connection: {error}"
        )

        raise DatabaseException(
            "Failed to establish Oracle database connection."
        ) from error
