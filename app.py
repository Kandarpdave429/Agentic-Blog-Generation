import uvicorn
from fastapi import FastAPI, Request
from src.graphs.graph_builder import GraphBuilder
from src.llms.groqllm import GroqLLM

import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# Optional: LANGSMITH is only needed if LangSmith logging is used
os.environ["LANGSMITH_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")

@app.post("/blogs")
async def create_blogs(request: Request):
    data = await request.json()
    topic = data.get("topic", "")
    language= data.get("language",'')

    if not topic:
        return {"error": "No topic provided in request"}

    # Get the LLM
    llm = GroqLLM().get_llm()

    # Build and run the graph
    graph_builder = GraphBuilder(llm)
    if language and topic:
        graph = graph_builder.setup_graph(usecase='language')
        state = graph.invoke({"topic": topic,"current_language":language.lower()})

    elif topic:
        graph = graph_builder.setup_graph(usecase='topic')
        state = graph.invoke({"topic": topic})


    return {"data": state}

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)



# import uvicorn
# from fastapi import FastAPI, Request
# from src.graphs.graph_builder import GraphBuilder
# from src.llms.groqllm import GroqLLM  # Assuming your file is named ollamallm.py

# app = FastAPI()

# @app.post("/blogs")
# async def create_blogs(request: Request):
#     data = await request.json()
#     topic = data.get("topic", "")

#     if not topic:
#         return {"error": "No topic provided."}

#     # Initialize LLM from Ollama
#     ollama_llm = OllamaLLM(model_name="gemma2:2b")
#     llm = ollama_llm.get_llm()

#     # Build and run the LangChain graph
#     graph_builder = GraphBuilder(llm)
#     graph = graph_builder.setup_graph(usecase='topic')
#     state = graph.invoke({"topic": topic})

#     return {"data": state}

# if __name__ == "__main__":
#     uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
