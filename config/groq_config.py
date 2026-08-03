import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

PROVIDER = "Groq"

MODEL = "openai/gpt-oss-20b"
