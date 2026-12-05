

import os

from dotenv import load_dotenv
from sqlalchemy.engine import URL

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


# PostgreSQL Configuration

POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")

POSTGRES_PORT = int(
    os.getenv("POSTGRES_PORT", "5433")
)

POSTGRES_DB = os.getenv(
    "POSTGRES_DB",
    "modular_ai_assistant",
)

POSTGRES_USER = os.getenv(
    "POSTGRES_USER",
    "modular_ai_assistant",
)

POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")


def get_database_url() -> URL:
    if not POSTGRES_PASSWORD:
        raise RuntimeError(
            "POSTGRES_PASSWORD is not set in .env"
        )

    return URL.create(
        drivername="postgresql+psycopg",
        username=POSTGRES_USER,
        password=POSTGRES_PASSWORD,
        host=POSTGRES_HOST,
        port=POSTGRES_PORT,
        database=POSTGRES_DB,
    )