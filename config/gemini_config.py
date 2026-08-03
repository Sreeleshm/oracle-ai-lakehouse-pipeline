import os
from dotenv import load_dotenv

load_dotenv()

API_KEY=os.getenv("GEMINI_API_KEY")

MODEL = "gemini-3.5-flash"