import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv(override=True)

# Fetch the Groq API Key from environment
key = os.getenv("GROQ_API_KEY")
print(f"Loaded GROQ API Key: {key}")

# Import and initialize the LLM
from langchain_groq import ChatGroq

llm = ChatGroq(
    api_key=key,
    model="llama3-8b-8192"  # Correct model name for LLaMA 3 (Groq naming)
)

# Invoke the model with a prompt
response = llm.invoke("Say hello")
print("Response from Groq LLM:", response)
