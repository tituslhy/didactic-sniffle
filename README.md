# didactic-sniffle
Exploring FastMCP's skills capabilities

## Layout

```
main.py                     # main MCP server
  ├─ mount(research)        #   research_web_search, research_crawl_url   (in-process composition)
  ├─ mount(proxy → fx)      #   fx_get_exchange_rate + skill://fx/...     (proxied over HTTP, skills=True)
  └─ SkillsDirectoryProvider(skills/main)
servers/research_server.py  # Tavily tools
servers/fx_server.py        # exchange-rate tool + skills/fx, its own process on :8001
skills/main/                # skills served by main
skills/fx/                  # skills served by fx (reach clients through main's proxy)
client_demo.py              # lists tools + skills, reads every skill, calls every tool
```

## Run

```bash
cp .env.example .env   # add TAVILY_API_KEY
make demo              # starts fx, then main (in order), then runs the demo client
make status            # what's running
make logs              # tail both servers
make down              # stop both
```

`make up` starts the servers without the demo. `make fx` / `make main` run one server in
the foreground for debugging (start fx first). Logs and pid files live in `.run/`.
