import os
"""03-agents/manual_agent.py — Thinking + tool loop with effort control."""
import anthropic

client = anthropic.Anthropic()
MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-6")

TOOLS = [
    {
        "name": "run_code",
        "description": "Execute Python code and return stdout.",
        "input_schema": {
            "type": "object",
            "properties": {"code": {"type": "string"}},
            "required": ["code"],
            "additionalProperties": False,
        },
        "strict": True,
    }
]


def run_code(code: str) -> str:
    """Stub sandbox — replace with a real executor."""
    return f"<stdout>ran: {code[:60]}</stdout>"


def agent_loop(task: str, effort: str = "high"):
    """
    effort controls thinking depth and token spend:
      low    — routine/classification tasks
      medium — default for Claude Opus 5.5
      high   — coding and agentic tasks (sweet spot)
      xhigh  — most agentic work
      max    — when correctness > cost
    """
    messages = [{"role": "user", "content": task}]

    while True:
        response = client.messages.create(
            model=MODEL,
            max_tokens=8192,
            thinking={"type": "adaptive", "display": "summarized"},
            output_config={"effort": effort},
            tools=TOOLS,
            messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})

        # Show thinking summary if present.
        for block in response.content:
            if block.type == "thinking" and block.thinking:
                print(f"[thinking] {block.thinking[:200]}...")

        if response.stop_reason != "tool_use":
            for block in response.content:
                if hasattr(block, "text"):
                    print(block.text)
            break

        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                result = run_code(**block.input)
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": result,
                })
        messages.append({"role": "user", "content": tool_results})


if __name__ == "__main__":
    agent_loop("Write and run a Python function that computes the first 10 Fibonacci numbers.")
