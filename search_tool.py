"""Free web search with DuckDuckGo (no API key needed)."""
from ddgs import DDGS


def search_web(topic: str, max_results: int = 8) -> list[dict]:
    """Return a list of results with 'title', 'href' and 'body'."""
    with DDGS(timeout=20) as ddgs:
        return list(ddgs.text(topic, max_results=max_results))


def format_results(results: list[dict]) -> str:
    """Turn results into numbered text. Snippets are cut to save Groq tokens."""
    blocks = []
    for number, item in enumerate(results, start=1):
        blocks.append(
            f"[{number}] {item.get('title', '')}\n"
            f"URL: {item.get('href', '')}\n"
            f"{item.get('body', '')[:400]}"
        )
    return "\n\n".join(blocks)
