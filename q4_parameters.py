import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

# Initialize Groq model with parameters
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.2,
    max_tokens=50
)

prompt = "Introduce yourself in 3 sentences."
response = llm.invoke(prompt)

print("=== Q4 Response (With Parameters) ===")
print(response.content)

print("\n=== Observation ===")
print("1. Temperature 0.2 makes the output more focused, deterministic, and factual.")
print("2. Max tokens = 50 limits the output length, causing the response to get cut off if it exceeds 50 tokens.")