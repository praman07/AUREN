---
name: crawl4ai
description: Crawl4AI local high-speed web scraping and extraction engine. Use when you need to crawl, scrape, extract clean markdown, or gather real-time data from any website or web application. Runs 100% locally with headless Chromium, bypassing JS anti-bot walls and rendering rich single-page applications into clean LLM-ready markdown.
---

# Crawl4AI Local Web Extraction Engine

Crawl4AI runs 100% locally inside the AUREN environment. It replaces conventional browser automation with ultra-fast, headless Chromium crawling that produces structured markdown, tables, and links directly.

## Capabilities

- **Ultra-Fast Crawling**: Headless execution with asynchronous parallel fetching.
- **Clean Markdown Output**: Automatically strips advertisements, cookie banners, navigation menus, and boilerplate text.
- **CSS-Scoped Extraction**: Restrict extraction to specific sections or articles using standard CSS selectors (`-s "#content"`).
- **SPA & Dynamic JS Execution**: Executes JavaScript, waits for hydration, and extracts fully rendered content.
- **Local MCP Integration**: Registered as an MCP tool service in AUREN (`crawl4ai_crawl_url`, `crawl4ai_extract_markdown`).

## CLI Usage

```sh
# Crawl a URL and print clean Markdown to stdout
crawl4ai https://example.com

# Save markdown output to a specific file
crawl4ai https://news.ycombinator.com -o /workspace/output/hn.md

# Scope extraction using CSS selectors
crawl4ai https://en.wikipedia.org/wiki/Artificial_intelligence -s "#mw-content-text"
```

## Python API

```python
import asyncio
from crawl4ai import AsyncWebCrawler

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url="https://example.com")
        print(result.markdown)

asyncio.run(main())
```

## MCP Tool Invocation

Agents configured with MCP tools can invoke `crawl4ai_crawl_url` directly:
- `url`: The target website to crawl (required).
- `css_selector`: Optional selector for focused scraping.
- `bypass_cache`: Set to true for live fresh content.
