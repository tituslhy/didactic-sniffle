"""Main MCP server: composes local tools, a proxied remote server, and skills.

- research_* tools: mounted in-process from servers.research_server
- fx_* tools + fx skills: proxied over HTTP to servers.fx_server (a separate process)
- main's own skills:      every folder under ./skills/main with a SKILL.md

Start the FX server first, then this one:

    uv run python -m servers.fx_server
    uv run python main.py                 # stdio
    uv run python main.py --http          # http://127.0.0.1:8000/mcp
"""

import os
import sys
from pathlib import Path

from fastmcp import FastMCP
from fastmcp.server import create_proxy
from fastmcp.skills.provider import SkillsDirectoryProvider

from servers.research_server import research

FX_URL = os.getenv("FX_URL", "http://127.0.0.1:8001/mcp")
SKILLS_DIR = Path(__file__).parent / "skills" / "main"

mcp = FastMCP("main")

# 1. Composition: mount an in-process FastMCP server.
mcp.mount(research, namespace="research")

# 2. Proxy: mount a proxy whose backend is the separately running FX server.
#    It forwards the FX server's tools and its skills. Without skills=True the skill
#    files still pass through as resources, but skills/list doesn't include them.
mcp.mount(create_proxy(FX_URL, name="fx-proxy", skills=True), namespace="fx")

# 3. Skills: serve ./skills/main over the MCP Skills extension (and as skill:// resources).
mcp.add_provider(SkillsDirectoryProvider(SKILLS_DIR, reload=True))


def main():
    if "--http" in sys.argv:
        mcp.run(transport="http", host="127.0.0.1", port=8000)
    else:
        mcp.run()


if __name__ == "__main__":
    main()
