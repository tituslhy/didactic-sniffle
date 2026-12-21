# Start order matters: main proxies to the FX server, so FX must be up first.
#
#   make up      start fx, wait for it, then start main (both in the background)
#   make demo    make up, then run the demo client against main over HTTP
#   make down    stop both
#   make status  show what's running
#   make logs    tail both logs
#   make fx / make main   run one server in the foreground

PY        := uv run python
RUN_DIR   := .run
FX_PORT   ?= 8001
MAIN_PORT ?= 8000
FX_URL    := http://127.0.0.1:$(FX_PORT)/mcp
MAIN_URL  := http://127.0.0.1:$(MAIN_PORT)/mcp

export FX_PORT
export FX_URL

.PHONY: up down restart status logs demo demo-local fx main fx-bg main-bg wait

up: fx-bg main-bg

# Each background target is a no-op if its server is already running.
fx-bg:
	@mkdir -p $(RUN_DIR)
	@if [ -f $(RUN_DIR)/fx.pid ] && kill -0 $$(cat $(RUN_DIR)/fx.pid) 2>/dev/null; then \
		echo "fx already running (pid $$(cat $(RUN_DIR)/fx.pid))"; \
	else \
		$(PY) -m servers.fx_server > $(RUN_DIR)/fx.log 2>&1 & echo $$! > $(RUN_DIR)/fx.pid; \
		$(MAKE) --no-print-directory wait URL=$(FX_URL) NAME=fx; \
	fi

main-bg: fx-bg
	@if [ -f $(RUN_DIR)/main.pid ] && kill -0 $$(cat $(RUN_DIR)/main.pid) 2>/dev/null; then \
		echo "main already running (pid $$(cat $(RUN_DIR)/main.pid))"; \
	else \
		$(PY) main.py --http > $(RUN_DIR)/main.log 2>&1 & echo $$! > $(RUN_DIR)/main.pid; \
		$(MAKE) --no-print-directory wait URL=$(MAIN_URL) NAME=main; \
	fi

# Poll until the server answers HTTP at all (any status code), for up to 30s.
wait:
	@for i in $$(seq 1 60); do \
		if curl -s -o /dev/null $(URL); then echo "$(NAME) up at $(URL)"; exit 0; fi; \
		sleep 0.5; \
	done; \
	echo "$(NAME) did not start; see $(RUN_DIR)/$(NAME).log"; tail -20 $(RUN_DIR)/$(NAME).log; exit 1

# Stop main first, then the server it proxies to.
down:
	@for name in main fx; do \
		if [ -f $(RUN_DIR)/$$name.pid ]; then \
			pid=$$(cat $(RUN_DIR)/$$name.pid); \
			if kill $$pid 2>/dev/null; then echo "stopped $$name (pid $$pid)"; fi; \
			rm -f $(RUN_DIR)/$$name.pid; \
		fi; \
	done

restart: down up

status:
	@for name in fx main; do \
		if [ -f $(RUN_DIR)/$$name.pid ] && kill -0 $$(cat $(RUN_DIR)/$$name.pid) 2>/dev/null; then \
			echo "$$name: running (pid $$(cat $(RUN_DIR)/$$name.pid))"; \
		else \
			echo "$$name: stopped"; \
		fi; \
	done

logs:
	@tail -f $(RUN_DIR)/fx.log $(RUN_DIR)/main.log

# Demo against main over HTTP (needs both servers).
demo: up
	@$(PY) client_demo.py --http

# Demo with main run in-process by the client (needs only fx).
demo-local: fx-bg
	@$(PY) client_demo.py

# Foreground runs, for debugging one server. Start fx before main.
fx:
	$(PY) -m servers.fx_server

main:
	$(PY) main.py --http
