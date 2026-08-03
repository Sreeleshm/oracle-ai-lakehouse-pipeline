import requests
import os
from config.groq_config import GROQ_API_KEY

# Grab the raw string from your Cloud Shell environment
api_key = GROQ_API_KEY #os.environ.get("GROQ_API_KEY")

# A quick safety check in case the terminal forgot your key
if not api_key:
    raise ValueError("API key is missing! Run 'source ~/.bashrc' in your terminal.")

url = "https://api.groq.com/openai/v1/models"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

response = requests.get(url, headers=headers)

# Print the list of available models
print(response.json())