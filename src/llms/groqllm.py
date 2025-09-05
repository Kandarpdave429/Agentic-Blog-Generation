from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

class GroqLLM:
    def __init__(self):
        load_dotenv(override=True)
    
    def get_llm(self):
        try:
            os.environ["GROQ_API_KEY"]=self.groq_api_key=os.getenv("GROQ_API_KEY")
            llm=ChatGroq(api_key=self.groq_api_key,model="llama3-8b-8192")
            return llm
        except Exception as e:
            raise ValueError(f"Error occured with exception: {e}")

# from langchain_community.llms import Ollama

# class OllamaLLM:
#     def __init__(self, model_name="gemma2:2b"):
#         self.model_name = model_name

#     def get_llm(self):
#         return Ollama(model=self.model_name)
