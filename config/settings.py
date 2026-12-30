import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")
GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY", "")
GOOGLE_PLACES_API_KEY = os.getenv("GOOGLE_PLACES_API_KEY", "")
AMADEUS_CLIENT_ID = os.getenv("AMADEUS_CLIENT_ID", "")
AMADEUS_CLIENT_SECRET = os.getenv("AMADEUS_CLIENT_SECRET", "")
RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY", "")
REDIS_URL = os.getenv("REDIS_URL", "")
OUTPUT_DIR = os.getenv("OUTPUT_DIR", "output")
DEBUG = os.getenv("DEBUG", "false").lower() == "true"

# ── LangSmith observability ───────────────────────────────────────
LANGCHAIN_API_KEY      = os.getenv("LANGCHAIN_API_KEY", "")
LANGCHAIN_TRACING_V2   = os.getenv("LANGCHAIN_TRACING_V2", "false")
LANGCHAIN_PROJECT      = os.getenv("LANGCHAIN_PROJECT", "multi-agent-trip-planner")
LANGCHAIN_ENDPOINT     = os.getenv("LANGCHAIN_ENDPOINT", "https://api.smith.langchain.com")

# Propagate to os.environ so LangChain's internal tracer picks them up
if LANGCHAIN_API_KEY:
    os.environ.setdefault("LANGCHAIN_API_KEY",    LANGCHAIN_API_KEY)
    os.environ.setdefault("LANGCHAIN_TRACING_V2", LANGCHAIN_TRACING_V2)
    os.environ.setdefault("LANGCHAIN_PROJECT",    LANGCHAIN_PROJECT)
    os.environ.setdefault("LANGCHAIN_ENDPOINT",   LANGCHAIN_ENDPOINT)

LLM_MODEL = "llama-3.3-70b-versatile"
LLM_TEMPERATURE = 0.3
MAX_RETRY_ATTEMPTS = 3


def get_llm(temperature: float = LLM_TEMPERATURE):
    """Return a ChatGroq instance."""

    key = os.environ.get("GROQ_API_KEY", "")

    if not key:
        raise RuntimeError(
            "GROQ_API_KEY is not set. "
            "Add it to your .env file."
        )

    from langchain_groq import ChatGroq

    return ChatGroq(
        model=LLM_MODEL,
        api_key=key,
        temperature=temperature
    )