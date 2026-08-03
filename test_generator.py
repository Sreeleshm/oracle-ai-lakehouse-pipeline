from ai.visualization.detector import detect_visualization
from ai.visualization.generator import generate_visualization
from ai.sql.executor import execute_sql


question = "Show the 5 most expensive parts as a bar chart"

sql = """
SELECT
    P_PARTKEY,
    P_NAME,
    P_RETAILPRICE
FROM PART
ORDER BY P_RETAILPRICE DESC
FETCH FIRST 5 ROWS ONLY
"""

dataframe = execute_sql(sql)

visualization = detect_visualization(question)

chart = generate_visualization(

    question,

    dataframe,

    visualization

)

print()

print("Generated   :", chart.generated)
print("Chart Type  :", chart.chart_type)
print("Chart Title :", chart.chart_title)
print("Chart File  :", chart.chart_file)
print("Error       :", chart.error)

