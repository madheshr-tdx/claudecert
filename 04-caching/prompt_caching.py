import os
"""04-caching/prompt_caching.py — Prompt caching patterns and diagnostics."""
import anthropic

client = anthropic.Anthropic()
MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-6")

# A large, stable system prompt (must be ≥ ~1024 tokens to actually cache).
STABLE_SYSTEM = "You are a technical writer.\n" + ("." * 4000)


def cache_demo(question: str, previous_response_id: str | None = None):
    """
    Prefix render order: tools -> system -> messages.
    Put the STABLE content first, VOLATILE content after the last breakpoint.
    """
    response = client.messages.create(
        model=MODEL,
        max_tokens=512,
        system=[
            {
                "type": "text",
                "text": STABLE_SYSTEM,
                "cache_control": {"type": "ephemeral"},  # Mark the stable prefix.
            }
        ],
        messages=[{"role": "user", "content": question}],
        # diagnostics lets you debug whether the cache prefix actually matched.
        diagnostics={"previous_message_id": previous_response_id},
    )

    u = response.usage
    print(f"cache_write : {u.cache_creation_input_tokens}")
    print(f"cache_read  : {u.cache_read_input_tokens}")
    print(f"input       : {u.input_tokens}")
    # diagnostics is populated in response.diagnostics — inspect it
    # when cache_read stays zero across repeated calls.
    return response.id, response.content[0].text


if __name__ == "__main__":
    print("=== Turn 1 (expect cache_write > 0) ===")
    rid, answer = cache_demo("Explain prompt caching in one paragraph.", previous_response_id=None)
    print(answer[:200])

    print("\n=== Turn 2 (expect cache_read > 0) ===")
    _, answer2 = cache_demo("How does cache invalidation work?", previous_response_id=rid)
    print(answer2[:200])
