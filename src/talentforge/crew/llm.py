# [BUG] cache_breakpoint injected into messages for non-Anthropic providers (Groq, OpenAI-compatible)
import talentforge.crew.patches

from crewai import LLM
from talentforge.core.config import settings

llm = LLM(
    model=f"groq/{settings.GROQ_MODEL}",
    api_key=settings.GROQ_API_KEY,
)