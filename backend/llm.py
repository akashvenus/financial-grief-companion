import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

def get_llm(temperature: float = 0.3, max_tokens: int = 8192):
    """Initialize and return the Gemini model via VertexAI."""
    return ChatGoogleGenerativeAI(
        model='gemini-2.5-flash-lite',
        temperature=temperature,
        max_tokens=max_tokens,
    )