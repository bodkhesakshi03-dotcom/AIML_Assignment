import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

# Load environment variables
load_dotenv()

def get_topic_details(topic: str):
    # Initialize Groq model
    llm = ChatGroq(model="llama-3.1-8b-instant")
    
    # Define a well-structured prompt template
    template = """
    You are an expert tutor. Provide detailed information about the topic: {topic}.
    
    Strictly format your response in the following format:
    1. Short Definition:
    (Provide a concise 1-2 sentence definition)

    2. Three Key Points:
    - Point 1
    - Point 2
    - Point 3

    3. One Real-Life Example:
    (Provide a real-world application)
    """
    
    prompt = PromptTemplate(input_variables=["topic"], template=template)
    chain = prompt | llm
    
    response = chain.invoke({"topic": topic})
    return response.content

if __name__ == "__main__":
    # Test with "Machine Learning" as required by Q9
    test_topic = "Machine Learning"
    print(f"=== Generating Structured Output for: {test_topic} ===\n")
    result = get_topic_details(test_topic)
    print(result)