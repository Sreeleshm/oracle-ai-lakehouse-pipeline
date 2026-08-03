from ai.prompts.sql_prompt import build_prompt

from ai.llm.llm_client import ask_llm


question = "Which are the top 5 suppliers with highest account balance."

prompt = build_prompt(question)

sql = ask_llm(prompt)

print(sql)
