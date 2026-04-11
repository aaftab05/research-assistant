import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL: str = "gemini-1.5-flash"          # Free-tier model
    DB_PATH: str = os.path.join(os.path.dirname(__file__), "db", "research.db")
    MAX_SEARCH_RESULTS: int = 5
    MAX_WIKI_CHARS: int = 3000
    CORS_ORIGINS: list = ["http://localhost:5173", "http://localhost:3000"]

settings = Settings()