# llm/gemini_client.py


from langchain_google_genai import ChatGoogleGenerativeAI
from config import GEMINI_MODEL, GEMINI_TEMPERATURE




def get_llm() -> ChatGoogleGenerativeAI:
"""Create Gemini LLM client."""
return ChatGoogleGenerativeAI(
model=GEMINI_MODEL,
temperature=GEMINI_TEMPERATURE
)