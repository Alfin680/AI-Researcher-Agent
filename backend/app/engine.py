import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

def get_llm():
    """
    Returns the LLM based on the environment.
    1. If APP_ENV is 'local', use Ollama (Free, runs on your GPU).
    2. If APP_ENV is 'production', use Groq (Free tier, fast cloud inference).
    """
    env = os.getenv("APP_ENV", "local")
    
    if env == "local":
        print("--- 🦙 RUNNING LOCALLY: Llama 3.2 (Ollama) ---")
        # Make sure you have run `ollama pull llama3.2` in your terminal first!
        return ChatOllama(
            model="llama3.2", 
            temperature=0, # 0 = precise, 1 = creative. For agents, we want precise.
            format="json"  # Crucial for tool calling reliability
        )
    
    elif env == "production":
        print("--- ⚡ RUNNING IN PROD: Llama 3 via Groq ---")
        groq_api_key = os.getenv("GROQ_API_KEY")
        if not groq_api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        
        return ChatGroq(
            model="llama3-70b-8192", # Much smarter model for production
            temperature=0,
            api_key=groq_api_key
        )

# Simple test to run this file directly
if __name__ == "__main__":
    llm = get_llm()
    response = llm.invoke("Hello, are you running locally or in the cloud?")
    print(response.content)