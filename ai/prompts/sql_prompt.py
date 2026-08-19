from ai.metadata.schema_loader import load_schema
from ai.metadata.table_descriptions import TABLE_DESCRIPTIONS

def build_prompt(user_question,conversation_context=""):
    schema = load_schema()

    prompt = f"""
You are an Oracle SQL Expert.

You are connected to an Oracle Autonomous AI Database.

Generate ONLY Oracle SQL.

Rules:

1. Return ONLY SQL.
2. Never explain the SQL.
3. Never use markdown.
4. Never use ```sql.
5. Never generate INSERT.
6. Never generate UPDATE.
7. Never generate DELETE.
8. Never generate DROP.
9. Never generate ALTER.
10. Use only SELECT statements.
11.Never create visualization.

Database Schema

"""

    for table, columns in schema.items():
        description = TABLE_DESCRIPTIONS.get(
            table,
            "No description available."
        )

        prompt += f"\nTable : {table}\n"
        prompt += f"Description : {description}\n\n"

        for column in columns:
            prompt += (
                f"    {column['column']} "
                f"({column['datatype']})\n"
            )

    prompt += "\n"

    prompt += f"""

context: {conversation_context}

User Question:

{user_question}

Important Rules:

- Use only tables listed above.
- Use only columns listed above.
- Do not invent table names.
- Do not invent column names.
- Generate valid Oracle SQL syntax.
- If the question cannot be answered using the available schema, return exactly:
  CANNOT_ANSWER
"""

    return prompt
