from openai import OpenAI

from config.openai_config import API_KEY, MODEL


client = OpenAI(
    api_key=API_KEY
)


def generate_sql(prompt):

    response = client.chat.completions.create(

        model=MODEL,

        messages=[
            {
                "role": "system",
                "content":
                "You are an Oracle SQL Expert."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0

    )

    sql = response.choices[0].message.content.strip()

    return sql
