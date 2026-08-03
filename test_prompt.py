from ai.prompts.sql_prompt import build_prompt

prompt = build_prompt(
    "Show top 10 customers."
)

print(prompt)
