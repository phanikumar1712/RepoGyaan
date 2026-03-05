from langchain_openai import ChatOpenAI
from app.config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, MODEL_NAME

def get_llm():
    return ChatOpenAI(
        model=MODEL_NAME,
        openai_api_key=OPENROUTER_API_KEY,
        openai_api_base=OPENROUTER_BASE_URL,
        temperature=0.2
    )