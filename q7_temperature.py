import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

prompt = "Write a short creative story about a robot learning to cook."
temperatures = [0.1, 0.7, 1.2]

for temp in temperatures:
    print("\n" + "="*40)
    print(f"=== Response with Temperature = {temp} ===")
    print("="*40)
    
    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=temp
    )
    
    response = llm.invoke(prompt)
    print(response.content)

print("\n" + "="*40)
print("=== Observation ===")
print("1. Temperature 0.1: Very structured, predictable, and simple storyline.")
print("2. Temperature 0.7: Balanced creativity, good engaging flow, and realistic narrative.")
print("3. Temperature 1.2: Highly creative, unpredictable, and imaginative plot details.")