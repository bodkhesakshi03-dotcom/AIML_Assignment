import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Initialize Groq model
llm = ChatGroq(model="llama-3.1-8b-instant")

print("=== Simple CLI Chatbot ===")
print("Type 'exit' to end the conversation.\n")

while True:
    user_input = input("You: ")
    
    if user_input.strip().lower() == "exit":
        print("Bot: Goodbye!")
        break
        
    if not user_input.strip():
        continue
        
    response = llm.invoke(user_input)
    print(f"Bot: {response.content}\n")