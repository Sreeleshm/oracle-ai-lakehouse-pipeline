
from extract.snowflake_extract import (
    get_connection,
    get_tables,
    export_table
)

from storage.object_storage import (
    upload_file,
    object_exists
)

from utils.logger import logger


def run_snowflake_pipeline():

    logger.info("========== Snowflake Pipeline Started ==========")

    conn = get_connection()

    try:

        tables = get_tables(conn)

        for table in tables:

            try:

                logger.info(f"Processing {table}")

                parquet_file = export_table(conn, table)

                object_name = f"snowflake/{table.lower()}.parquet"

                if object_exists("bronze", object_name):

                    logger.info(f"{object_name} already exists. Skipping upload.")

                    print(f"Skipped : {object_name}")

                else:

                    upload_file(
                        parquet_file,
                        "bronze",
                        object_name
                    )

                    logger.info(f"{object_name} uploaded successfully.")

                    print(f"Uploaded : {object_name}")

            except Exception as e:

                logger.exception(f"{table} failed: {e}")

    finally:

        conn.close()

        logger.info("========== Snowflake Pipeline Finished ==========")
