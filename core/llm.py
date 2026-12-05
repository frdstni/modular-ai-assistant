
from typing import Any

from openai import OpenAI

from core.config import MODEL_NAME, OPENROUTER_API_KEY
from tools.registry import TOOL_SCHEMAS

client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1",
)


def ask_model(prompt: str) -> str:
    response = client.responses.create(
        model=MODEL_NAME,
        input=prompt,
    )

    return response.output_text


def ask_model_with_tools(
    input_items: str | list[dict[str, Any]],
):
    response = client.responses.create(
        model=MODEL_NAME,
        input=input_items,
        tools=TOOL_SCHEMAS,
        tool_choice="auto",
    )

    return response
