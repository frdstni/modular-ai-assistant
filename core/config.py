
import os

from dotenv import load_dotenv

load_dotenv()

PROJECT_NAME = os.getenv(
    "PROJECT_NAME",
    "Modular AI Assistant",
)

MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "nvidia/nemotron-3-ultra-550b-a55b:free",
)

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
