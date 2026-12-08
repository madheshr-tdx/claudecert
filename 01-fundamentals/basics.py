import os
"""01-fundamentals/basics.py — Messages API core concepts."""
import anthropic

client = anthropic.Anthropic()
MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-6")


def simple_request():
    """Single-turn request with the Messages API."""
    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        system="You are a concise technical assistant.",
        messages=[{"role": "user", "content": "What is prompt caching and why does it matter?"}],
    )
    # stop_reason tells you WHY generation stopped:
    #   "end_turn" = model finished naturally
    #   "max_tokens" = hit the ceiling (increase max_tokens or use streaming)
    #   "tool_use" = model called a tool
    #   "refusal" = safety classifier declined (check stop_details.category)
    print(f"stop_reason: {response.stop_reason}")
    print(response.content[0].text)
    return response


def multi_turn():
    """Multi-turn conversation — always pass the full history."""
    messages = [
        {"role": "user", "content": "Name three Claude model families."},
    ]
    r1 = client.messages.create(model=MODEL, max_tokens=256, messages=messages)
    # Append the full content list (not just text) so thinking/tool blocks survive.
    messages.append({"role": "assistant", "content": r1.content})
    messages.append({"role": "user", "content": "Which is best for coding tasks?"})

    r2 = client.messages.create(model=MODEL, max_tokens=512, messages=messages)
    print(r2.content[0].text)


def inspect_usage():
    """Usage object shows token breakdown — essential for cost analysis."""
    r = client.messages.create(
        model=MODEL,
        max_tokens=128,
        messages=[{"role": "user", "content": "Say hello."}],
    )
    u = r.usage
    print(f"input: {u.input_tokens}  output: {u.output_tokens}")
    print(f"cache_read: {u.cache_read_input_tokens}  cache_write: {u.cache_creation_input_tokens}")


if __name__ == "__main__":
    simple_request()
    multi_turn()
    inspect_usage()
