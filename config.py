import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)
CHAT_MODEL = os.getenv("CHAT_MODEL", "openai/gpt-6-luna")
EMBED_MODEL = os.getenv("EMBED_MODEL", "openai/text-embedding-3-small")
STT_MODEL = os.getenv("STT_MODEL", "openai/whisper-large-v3")

def client():
    key = os.getenv("OPENROUTER_API_KEY")
    if not key:
        raise RuntimeError("OPENROUTER_API_KEY is missing from .env")
    return OpenAI(base_url="https://openrouter.ai/api/v1", api_key=key)