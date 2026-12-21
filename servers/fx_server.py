"""FX MCP server: the exchange-rate tool and its skill, run as its own process over HTTP.

The main server does not import this module; it reaches it through an MCP proxy,
which forwards both the tool and the skill.

    uv run python -m servers.fx_server        # serves http://127.0.0.1:8001/mcp
"""

import os
from pathlib import Path

from fastmcp import FastMCP
from fastmcp.skills.provider import SkillsDirectoryProvider

from tools.exchange_rate_tools import get_exchange_rate

FX_HOST = os.getenv("FX_HOST", "127.0.0.1")
FX_PORT = int(os.getenv("FX_PORT", "8001"))
SKILLS_DIR = Path(__file__).parent.parent / "skills" / "fx"

fx = FastMCP("fx")
fx.tool(get_exchange_rate)
fx.add_provider(SkillsDirectoryProvider(SKILLS_DIR, reload=True))


if __name__ == "__main__":
    fx.run(transport="http", host=FX_HOST, port=FX_PORT)
