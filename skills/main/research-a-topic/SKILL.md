---
name: research-a-topic
description: Research a topic on the web and write a short sourced brief. Use when asked to look something up, investigate a question, or summarise what sources say about a subject.
---

# Research a topic

Use the `research_web_search` and `research_crawl_url` tools from this server.

1. Turn the request into one to three focused search queries.
2. Call `research_web_search` for each query. Keep the three to five most relevant results.
3. If a result's snippet isn't enough to answer, call `research_crawl_url` on that page.
4. Write the brief using `template.md` in this skill. Cite every claim with its URL.

If a tool returns an `error` key, say which step failed and continue with the sources you have.
