import os
"""02-tool-use/function_calling.py — Manual tool-use loop."""
import json
import anthropic

client = anthropic.Anthropic()
MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-6")

TOOLS = [
    {
        "name": "get_weather",
        "description": "Get the current weather for a city.",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "City name, e.g. 'Toronto'"},
            },
            "required": ["city"],
            "additionalProperties": False,
        },
        "strict": True,  # Guarantees tool_use.input validates the schema exactly.
    }
]


def get_weather(city: str) -> str:
    """Stub — replace with a real weather API call."""
    return f"Sunny, 22°C in {city}."


def run_tool_loop(user_message: str):
    messages = [{"role": "user", "content": user_message}]

    while True:
        response = client.messages.create(
            model=MODEL,
            max_tokens=1024,
            tools=TOOLS,
            messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason != "tool_use":
            # Model finished — print the final text and exit the loop.
            for block in response.content:
                if hasattr(block, "text"):
                    print(block.text)
            break

        # Execute all tool calls and collect results in ONE user message.
        # Splitting them across multiple messages trains the model to stop
        # making parallel calls.
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                result = get_weather(**block.input)
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": result,
                })
        messages.append({"role": "user", "content": tool_results})


if __name__ == "__main__":
    run_tool_loop("What's the weather like in Paris and Tokyo?")
