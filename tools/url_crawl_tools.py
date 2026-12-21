from dotenv import find_dotenv, load_dotenv
from tavily import TavilyClient

_ = load_dotenv(find_dotenv())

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