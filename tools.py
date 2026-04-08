from crewai import LLM
from dotenv import load_dotenv
import os

load_dotenv()

# Dummy OpenAI key to satisfy any tool validation
os.environ["OPENAI_API_KEY"] = "sk-dummy"

# Use Groq LLM (free tier available)
llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

# Simple dummy function for YouTube search
def yt_tool(query: str) -> str:
    """Search for videos on YouTube channels. Returns video information and transcripts."""
    return f"YouTube search results for: {query}"

