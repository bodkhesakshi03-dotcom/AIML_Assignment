import os
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI

load_dotenv()

llm = ChatMistralAI(model="mistral-small-2603")

prompt = "Explain what is Artificial Intelligence in simple words."
response = llm.invoke(prompt)

print("=== Mistral Model Response ===")
print(response.content)