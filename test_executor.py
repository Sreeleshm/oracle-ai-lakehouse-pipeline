from ai.sql.executor import execute_sql


sql = """
SELECT *
FROM CUSTOMER
FETCH FIRST 5 ROWS ONLY
"""


try:

    dataframe = execute_sql(sql)

    print(dataframe)

except Exception as error:

    print(error)
