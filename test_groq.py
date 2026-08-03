import os
from groq import Groq

# The client automatically looks for the GROQ_API_KEY environment variable
client = Groq()

# Create the request
response = client.chat.completions.create(
    model="llama3-8b-8192", # A highly capable, extremely fast free model
    messages=[
        {
            "role": "system",
            "content": "You are a database expert. Return ONLY valid SQL."
        },
        {
            "role": "user",
            "content": "Write a query to select all users created yesterday."
        }
    ],
    temperature=0.1, # Keep this low (0.0 to 0.2) for strict coding/SQL tasks
)

# Print the AI's response
print(response.choices[0].message.content)
