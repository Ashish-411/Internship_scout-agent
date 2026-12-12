import os
from dotenv import load_dotenv
from smolagents import CodeAgent, LiteLLMModel, DuckDuckGoSearchTool, VisitWebpageTool

load_dotenv()

def create_agent():
    """Initialized and returns the smolagents CodeAgent"""

    #Get model Id from .env, fallback to llama3.1
    model_id = os.getenv("OLLAMA_MODEL","ollama_chat/llama3.1")

    # 1. Initialize the local LLM via LiteLLM 
    model = LiteLLMModel(model_id=model_id)

    # 2. Initialize the CodeAgent
    # we give it web search tools so it can find internships
    agent = CodeAgent(
        tools=[DuckDuckGoSearchTool(),VisitWebpageTool()],
        model=model,
        max_steps=6 #limit the steps to prevent infinite loops if model gets stuck
    )
    return agent
