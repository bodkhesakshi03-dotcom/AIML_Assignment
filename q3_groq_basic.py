import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Environment variables 
load_dotenv()

# Groq model initialize 
llm = ChatGroq(model="llama-3.1-8b-instant")

# Prompt 
response = llm.invoke("Introduce yourself in 3 sentences.")

# Response 
print("=== Groq Model Response ===")
print(response.content)