import os
"""07-architecture/cost_optimization.py — Cost levers in priority order."""
import anthropic

client = anthropic.Anthropic()

# Lever 1: Use the right model for the task.
#   claude-haiku-5-5  — classification, extraction, simple Q&A ($0.10/$0.50 per MTok)
#   claude-sonnet-5-5 — everyday coding, agentic work   ($2/$10)
#   claude-opus-5-5   — complex reasoning, default       ($4/$20)

# Lever 2: Effort controls thinking depth within one model.
#   low    — chat, classification
#   medium — balanced (default for Opus 5.5 and Haiku 5.5)
#   high   — coding, agentic (default for Sonnet 5.5)
#   xhigh  — most agentic work
#   max    — correctness > cost


def cost_aware_request(prompt: str, task_type: str = "classification"):
    model_map = {
        "classification": ("claude-haiku-5-5", "low"),
        "coding": ("claude-opus-5-5", "high"),
        "analysis": ("claude-opus-5-5", "medium"),
    }
    model, effort = model_map.get(task_type, ("claude-opus-5-5", "medium"))

    response = client.messages.create(
        model=model,
        max_tokens=512,
        output_config={"effort": effort},
        messages=[{"role": "user", "content": prompt}],
    )
    u = response.usage
    # Approximate cost (input at model rate, output at ~5x input rate for Opus).
    total_tokens = u.input_tokens + u.output_tokens
    print(f"model={model}  effort={effort}  tokens={total_tokens}")
    return response.content[0].text


# Lever 3: Prompt caching — see 04-caching/prompt_caching.py
# Lever 4: Batching — see 07-architecture/batch_processing.py


if __name__ == "__main__":
    cost_aware_request("Is this review positive or negative? 'Great product!'", "classification")
    cost_aware_request("Review this Python function for bugs: def add(a, b): return a - b", "coding")
