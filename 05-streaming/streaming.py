import os
"""05-streaming/streaming.py — Streaming patterns for long outputs."""
import anthropic

client = anthropic.Anthropic()
MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-6")


def stream_text(prompt: str):
    """Use streaming for large max_tokens to avoid HTTP timeouts.

    Rule of thumb: stream when max_tokens > ~16K.
    Use get_final_message() when you only need the complete response.
    """
    with client.messages.stream(
        model=MODEL,
        max_tokens=64000,
        thinking={"type": "adaptive", "display": "summarized"},
        messages=[{"role": "user", "content": prompt}],
    ) as stream:
        # Stream text chunks to the user in real time.
        for text in stream.text_stream:
            print(text, end="", flush=True)
        print()

        # get_final_message() waits for the complete response —
        # use this when you need usage stats or the full content list.
        final = stream.get_final_message()
        print(f"\nstop_reason : {final.stop_reason}")
        print(f"output tokens: {final.usage.output_tokens}")


def stream_with_tools(prompt: str):
    """Streaming with tools — always use get_final_message() to get tool calls."""
    tools = [
        {
            "name": "search",
            "description": "Search for information.",
            "input_schema": {
                "type": "object",
                "properties": {"query": {"type": "string"}},
                "required": ["query"],
                "additionalProperties": False,
            },
        }
    ]
    with client.messages.stream(
        model=MODEL,
        max_tokens=4096,
        tools=tools,
        messages=[{"role": "user", "content": prompt}],
    ) as stream:
        final = stream.get_final_message()

    if final.stop_reason == "tool_use":
        for block in final.content:
            if block.type == "tool_use":
                print(f"Tool called: {block.name}({block.input})")
    return final


if __name__ == "__main__":
    stream_text("Write a 500-word explanation of transformer attention mechanisms.")
