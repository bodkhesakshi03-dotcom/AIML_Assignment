import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_mistralai import ChatMistralAI

# Load environment variables
load_dotenv()

def main():
    print("==========================================")
    print("    MULTI-MODEL ASSISTANT MINI PROJECT    ")
    print("==========================================")

    # Validate presence of API keys
    groq_key = os.getenv("GROQ_API_KEY")
    mistral_key = os.getenv("MISTRAL_API_KEY")

    while True:
        print("\nChoose a Model:")
        print("1. Groq (llama-3.1-8b-instant)")
        print("2. Mistral (mistral-small-2603)")
        print("Type 'quit' to exit")
        
        choice = input("\nEnter your choice (1/2/quit): ").strip().lower()

        if choice == "quit":
            print("\nExiting Assistant. Goodbye!")
            break

        if choice not in ["1", "2"]:
            print("Invalid choice! Please select 1, 2, or type 'quit'.")
            continue

        question = input("\nEnter your question: ").strip()
        
        if question.lower() == "quit":
            print("\nExiting Assistant. Goodbye!")
            break
            
        if not question:
            print("Question cannot be empty!")
            continue

        try:
            if choice == "1":
                if not groq_key:
                    raise ValueError("GROQ_API_KEY is missing in your .env file!")
                print("\n[Fetching response from Groq...]")
                llm = ChatGroq(model="llama-3.1-8b-instant")
                response = llm.invoke(question)
                print("\n--- Groq Response ---")
                print(response.content)

            elif choice == "2":
                if not mistral_key:
                    raise ValueError("MISTRAL_API_KEY is missing in your .env file!")
                print("\n[Fetching response from Mistral...]")
                llm = ChatMistralAI(model="mistral-small-2603")
                response = llm.invoke(question)
                print("\n--- Mistral Response ---")
                print(response.content)

        except Exception as e:
            print(f"\n[Error]: {e}")

if __name__ == "__main__":
    main()