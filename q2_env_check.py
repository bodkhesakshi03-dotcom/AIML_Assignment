import os
from dotenv import load_dotenv

load_dotenv()

groq_key = os.getenv("GROQ_API_KEY")
mistral_key = os.getenv("MISTRAL_API_KEY")

if groq_key and mistral_key:
    print("API keys are loaded successfully!")
else:
    print("Error: Some API keys are missing in .env file.")