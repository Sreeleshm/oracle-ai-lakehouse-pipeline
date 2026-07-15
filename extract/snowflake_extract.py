
import snowflake.connector
import pandas as pd

from config.snowflake_config import *


def get_connection():

    conn = snowflake.connector.connect(
        account=ACCOUNT,
        user=USER,
        password=PASSWORD,
        warehouse=WAREHOUSE,
        database=DATABASE,
        schema=SCHEMA,
        role=ROLE
    )

    cursor = conn.cursor()

    print(f"WAREHOUSE = '{WAREHOUSE}'")

    cursor.execute(f'USE WAREHOUSE "{WAREHOUSE}"')
    cursor.execute(f'USE DATABASE "{DATABASE}"')
    cursor.execute(f'USE SCHEMA "{SCHEMA}"')

    cursor.close()

    return conn


def get_tables(conn):

    cursor = conn.cursor()

    cursor.execute("SHOW TABLES")

    tables = []

    for row in cursor.fetchall():
        tables.append(row[1])

    cursor.close()

    return tables


def export_table(conn, table):

    cursor = conn.cursor()

    cursor.execute(f"""
        SELECT *
        FROM {table}
    """)

    columns = [col[0] for col in cursor.description]

    rows = cursor.fetchall()

    df = pd.DataFrame(rows, columns=columns)

    filename = f"parquet/{table.lower()}.parquet"

    df.to_parquet(
        filename,
        index=False
    )

    cursor.close()

    return filename
