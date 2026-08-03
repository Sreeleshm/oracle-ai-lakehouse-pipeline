from ai.llm.openai_client import generate_sql
from ai.prompts.sql_prompt import build_prompt

question = "Show the top 10 customers."

prompt = build_prompt(question)

sql = generate_sql(prompt)

print(sql)

