
import json

from sqlalchemy.exc import SQLAlchemyError

from tools.registry import TOOLS


def execute_tool(item):
    tool_function = TOOLS.get(item.name)

    if tool_function is None:
        return None, f"Unknown tool: {item.name}"

    try:
        arguments = json.loads(item.arguments)

        if not isinstance(arguments, dict):
            return None, "Tool arguments must be a JSON object."

        result = tool_function(**arguments)

        return result, None

    except (
        json.JSONDecodeError,
        TypeError,
        ValueError,
        ZeroDivisionError,
        SQLAlchemyError,
    ) as error:
        return None, str(error)
