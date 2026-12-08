import os
"""02-tool-use/tool_runner.py — SDK Tool Runner (no manual loop needed)."""
import anthropic
from anthropic import Anthropic

client = Anthropic()
MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-6")


# The @beta_tool decorator registers the function as a tool.
# The SDK generates the JSON schema from the type annotations and docstring.
@anthropic.beta_tool
def search_docs(query: str, max_results: int = 5) -> str:
    """Search the documentation for a given query.

    Args:
        query: The search query string.
        max_results: Maximum number of results to return (1-20).
    """
    # Stub — replace with a real search call.
    return f"Found {max_results} results for '{query}': [doc1, doc2, ...]"


@anthropic.beta_tool
def get_page(url: str) -> str:
    """Fetch the content of a documentation page.

    Args:
        url: The URL of the page to fetch.
    """
    return f"Content of {url}: ..."


def main():
    runner = client.beta.messages.tool_runner(
        model=MODEL,
        max_tokens=2048,
        tools=[search_docs, get_page],
        messages=[{"role": "user", "content": "Find docs about prompt caching and summarize them."}],
    )
    # The runner handles the tool-call loop automatically.
    result = runner.until_done()
    for block in result.content:
        if hasattr(block, "text"):
            print(block.text)


if __name__ == "__main__":
    main()
