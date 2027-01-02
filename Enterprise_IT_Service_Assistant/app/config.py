import os
from dotenv import load_dotenv


load_dotenv()


def _positive_int_env(name: str, default: int) -> int:
    """Return a positive int from the environment, else the default.

    A typo such as MAX_AGENT_STEPS=four (or 0/-1) previously crashed
    the app at import time or left the agent with no steps to run.
    """
    try:
        value = int(os.getenv(name, str(default)))
    except ValueError:
        return default
    return value if value > 0 else default


OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
).rstrip("/")

CHAT_MODEL = os.getenv(
    "CHAT_MODEL",
    "qwen2.5:3b"
)

EMBED_MODEL = os.getenv(
    "EMBED_MODEL",
    "nomic-embed-text"
)

MAX_AGENT_STEPS = _positive_int_env("MAX_AGENT_STEPS", 4)
