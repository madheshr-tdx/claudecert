import os
"""06-structured-outputs/structured.py — Guaranteed JSON output via output_config."""
import json
import anthropic

client = anthropic.Anthropic()
MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-6")

SCHEMA = {
    "type": "object",
    "properties": {
        "summary": {"type": "string"},
        "key_points": {"type": "array", "items": {"type": "string"}},
        "sentiment": {"type": "string", "enum": ["positive", "neutral", "negative"]},
        "confidence": {"type": "number", "minimum": 0, "maximum": 1},
    },
    "required": ["summary", "key_points", "sentiment", "confidence"],
    "additionalProperties": False,
}

TEXT_TO_ANALYZE = """
Claude's prompt caching feature dramatically reduces costs for applications
that repeatedly use large system prompts or document context. Cache hits
typically save 90% on cached tokens.
"""


def analyze_with_structured_output(text: str) -> dict:
    # messages.parse() validates the response against your schema automatically.
    response = client.messages.parse(
        model=MODEL,
        max_tokens=1024,
        output_config={"format": {"type": "json_schema", "json_schema": SCHEMA}},
        messages=[
            {
                "role": "user",
                "content": f"Analyze this text:\n\n{text}",
            }
        ],
    )
    # The response content is guaranteed to match SCHEMA.
    return json.loads(response.content[0].text)


if __name__ == "__main__":
    result = analyze_with_structured_output(TEXT_TO_ANALYZE)
    print(json.dumps(result, indent=2))
