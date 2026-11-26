
from agents import function_tool
from ddgs import DDGS


@function_tool
def web_search(query: str) -> str:
    """Search the internet for information about a query."""

    try:
        results = DDGS().text(query, max_results=5)

        if not results:
            return "No search results found."

        output = []

        for result in results:
            output.append(
                f"Title: {result.get('title', '')}\n"
                f"URL: {result.get('href', '')}\n"
                f"Information: {result.get('body', '')}"
            )

        return "\n\n".join(output)

    except Exception as e:
        return f"Search error: {e}"
