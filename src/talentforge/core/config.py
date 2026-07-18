from pathlib import Path

from dotenv import load_dotenv
import os

load_dotenv()


class Settings:
    GROQ_MODEL: str = os.getenv("GROQ_MODEL")
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY")
    # GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY")
    # LANGCHAIN_API_KEY: str = os.getenv("LANGCHAIN_API_KEY")
    CHROMA_EMBEDDING_MODEL: str = os.getenv("CHROMA_EMBEDDING_MODEL")
    BASE_DIR = Path(__file__).resolve().parents[3]
    DATA_DIR = BASE_DIR / "data"
    POLICY_DIR = DATA_DIR / "policies"
    CHROMA_DB_DIR = DATA_DIR / "db"


settings = Settings()
