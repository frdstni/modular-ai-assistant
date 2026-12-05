
from core.llm import ask_model_with_tools
from tools.executor import execute_tool

MAX_TOOL_ROUNDS = 8


def main():
    user_input = input("You: ").strip()

    if not user_input:
        print("Assistant: Please enter a message.")
        return

    input_items = [
        {
            "role": "user",
            "content": user_input,
        }
    ]

    for round_number in range(MAX_TOOL_ROUNDS + 1):

        response = ask_model_with_tools(input_items)

        function_calls = [
            item
            for item in response.output
            if item.type == "function_call"
        ]

        if not function_calls:
            print(f"Assistant: {response.output_text}")
            return

        if round_number == MAX_TOOL_ROUNDS:
            print("Assistant: Maximum tool-call limit reached.")
            return

        input_items.extend(response.output)

        for item in function_calls:

            result, error = execute_tool(item)

            if error:
                tool_output = f"Tool execution error: {error}"
            else:
                tool_output = str(result)

            input_items.append(
                {
                    "type": "function_call_output",
                    "call_id": item.call_id,
                    "output": tool_output,
                }
            )


if __name__ == "__main__":
    main()
