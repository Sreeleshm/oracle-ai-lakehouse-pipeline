from ai.database.connection import get_connection
from ai.exceptions import (
    SQLException
)
from utils.logger import logger

def load_schema():

    try:

        conn = get_connection()
        cursor = conn.cursor()

        schema = {}

        # Get all tables in BRONZE schema
        cursor.execute("""
            SELECT table_name
            FROM user_tables
        WHERE table_name NOT LIKE '%$%'
            ORDER BY table_name
        """)

        tables = cursor.fetchall()

        for table in tables:

            table_name = table[0]

            cursor.execute("""
                SELECT
                    column_name,
                    data_type
                FROM user_tab_columns
                WHERE table_name = :1
                ORDER BY column_id
            """, [table_name])

            columns = cursor.fetchall()

            schema[table_name] = [
            {
                    "column": col[0],
                    "datatype": col[1]
            }
            for col in columns
        ]

        cursor.close()
        conn.close()

    except Exception as error:

        logger.exception(error)

        raise SQLException(
            "Failed to execcute the SQL."
        ) from error

    return schema
