"""Research MCP server: the two Tavily tools, composed into the main server by mounting."""

from fastmcp import FastMCP

from tools.url_crawl_tools import crawl_url
from tools.web_search_tools import web_search

research = FastMCP("research")
research.tool(web_search)
research.tool(crawl_url)


if __name__ == "__main__":
    research.run()
