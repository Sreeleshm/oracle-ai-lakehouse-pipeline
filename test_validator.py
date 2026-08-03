from ai.sql.validator import validate_sql


sql = """
SELECT *
FROM CUSTOMER
"""


try:

    clean_sql = validate_sql(sql)

    print(clean_sql)

except Exception as e:

    print(e)
