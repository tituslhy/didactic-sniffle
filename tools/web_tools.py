from dotenv import find_dotenv, load_dotenv
from tavily import TavilyClient

_ = load_dotenv(find_dotenv())

def web_search(query: str):
    """Perform a web search using the Tavily API.

    Args:
        query: The search query string.

    Returns:
        A dictionary containing the search results, or an error message if the request fails.
    """
    try:
        client = TavilyClient()
        response = client.search(query)
        return response
    except Exception as e:  # noqa: BLE001
        return {"error": f"Web search failed: {e}"}
    
def crawl_url(url: str):
    """Crawl a URL using the Tavily API.

    Args:
        url: The URL to crawl.

    Returns:
        A dictionary containing the crawled data, or an error message if the request fails.
    """
    try:
        client = TavilyClient()
        response = client.crawl(url)
        return response
    except Exception as e:  # noqa: BLE001
        return {"error": f"URL crawl failed: {e}"}
