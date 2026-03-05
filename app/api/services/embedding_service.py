from langchain_openai import OpenAIEmbeddings
from app.config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL

def get_embeddings():
    return OpenAIEmbeddings(
        model="text-embedding-3-small",
        openai_api_key=OPENROUTER_API_KEY,
        openai_api_base=OPENROUTER_BASE_URL,
    )

