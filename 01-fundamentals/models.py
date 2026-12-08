"""01-fundamentals/models.py — Discover models via the Models API."""
import anthropic

client = anthropic.Anthropic()


def list_models():
    """Live capability lookup — never hard-code context windows."""
    for model in client.models.list():
        print(f"{model.id:40}  ctx={model.max_input_tokens:>8}  out={model.max_tokens:>7}")


def retrieve_model():
    model = client.models.retrieve("claude-opus-5-5")
    print(f"display_name : {model.display_name}")
    print(f"context window: {model.max_input_tokens:,} tokens")
    print(f"max output   : {model.max_tokens:,} tokens")
    print(f"capabilities : {model.capabilities}")


if __name__ == "__main__":
    list_models()
    print()
    retrieve_model()
