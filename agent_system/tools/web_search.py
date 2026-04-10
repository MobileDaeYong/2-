import httpx

web_search_tool = {
    "name": "web_search",
    "description": (
        "Search the web for current information. Use this to find facts, "
        "recent news, documentation, or any information you don't have."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "The search query to look up",
            },
            "max_results": {
                "type": "integer",
                "description": "Maximum number of results to return (default: 5)",
                "default": 5,
            },
        },
        "required": ["query"],
    },
}


def execute_web_search(query: str, max_results: int = 5) -> str:
    """
    Execute a web search using the DuckDuckGo Instant Answer API.
    Returns a formatted string of results.
    """
    try:
        with httpx.Client(timeout=10.0) as client:
            response = client.get(
                "https://api.duckduckgo.com/",
                params={
                    "q": query,
                    "format": "json",
                    "no_redirect": "1",
                    "no_html": "1",
                },
            )
            response.raise_for_status()
            data = response.json()

        results = []

        if data.get("AbstractText"):
            results.append(f"Summary: {data['AbstractText']}")
            if data.get("AbstractURL"):
                results.append(f"Source: {data['AbstractURL']}")

        related = data.get("RelatedTopics", [])[:max_results]
        for topic in related:
            if isinstance(topic, dict) and topic.get("Text"):
                results.append(f"- {topic['Text']}")
                if topic.get("FirstURL"):
                    results.append(f"  URL: {topic['FirstURL']}")

        if not results:
            return f"No results found for: {query}"

        return "\n".join(results)

    except Exception as e:
        return f"Search error: {e}"
