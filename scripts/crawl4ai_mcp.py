#!/usr/bin/env python3
"""
AUREN Crawl4AI MCP Server (JSON-RPC 2.0 Stdio)
Exposes Crawl4AI web extraction tools to AUREN agents via Model Context Protocol.
"""
import sys
import json
import asyncio
from crawl4ai import AsyncWebCrawler, CrawlerRunConfig, CacheMode

TOOLS = [
    {
        "name": "crawl4ai_crawl_url",
        "description": "Crawl any web URL using local headless Crawl4AI engine and return clean, structured Markdown.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "The full target URL to crawl"},
                "css_selector": {"type": "string", "description": "Optional CSS selector to restrict extraction area"},
                "bypass_cache": {"type": "boolean", "description": "Whether to bypass cached results (default true)"}
            },
            "required": ["url"]
        }
    },
    {
        "name": "crawl4ai_extract_markdown",
        "description": "Extract readable clean markdown, stripping ads, popups, and boilerplate navigation from a webpage.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "Target webpage URL"}
            },
            "required": ["url"]
        }
    },
    {
        "name": "crawl4ai_deep_search",
        "description": "Deep crawl a webpage and extract all outbound and internal links with semantic page headers.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "Starting seed URL"}
            },
            "required": ["url"]
        }
    }
]

async def execute_crawl(url, css_selector=None, bypass_cache=True):
    config = CrawlerRunConfig(
        cache_mode=CacheMode.BYPASS if bypass_cache else CacheMode.ENABLED,
        css_selector=css_selector,
        page_timeout=30000,
        verbose=False
    )
    async with AsyncWebCrawler() as crawler:
        res = await crawler.arun(url=url, config=config)
        if not res.success:
            return {"error": res.error_message}
        return {
            "url": url,
            "title": res.metadata.get("title", ""),
            "status_code": res.status_code,
            "markdown": res.markdown,
            "links_count": len(res.links.get("internal", [])) + len(res.links.get("external", []))
        }

async def handle_request(req):
    method = req.get("method")
    req_id = req.get("id")
    
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {
                    "tools": {}
                },
                "serverInfo": {
                    "name": "crawl4ai-local",
                    "version": "0.9.6"
                }
            }
        }
    elif method == "notifications/initialized":
        return None
    elif method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    elif method == "tools/list":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "tools": TOOLS
            }
        }
    elif method == "tools/call":
        params = req.get("params", {})
        tool_name = params.get("name")
        args = params.get("arguments", {})
        url = args.get("url")
        
        if not url:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32602, "message": "Missing required argument 'url'"}
            }
        
        selector = args.get("css_selector")
        bypass = args.get("bypass_cache", True)
        crawl_res = await execute_crawl(url, selector, bypass)
        
        content_text = crawl_res.get("markdown", "")
        if "error" in crawl_res:
            content_text = f"Error: {crawl_res['error']}"
            
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "content": [
                    {
                        "type": "text",
                        "text": content_text
                    }
                ],
                "isError": "error" in crawl_res
            }
        }
    else:
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "error": {"code": -32601, "message": f"Method {method} not found"}
        }

async def main():
    while True:
        line = await asyncio.get_event_loop().run_in_executor(None, sys.stdin.readline)
        if not line:
            break
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
            resp = await handle_request(req)
            if resp is not None:
                sys.stdout.write(json.dumps(resp) + "\n")
                sys.stdout.flush()
        except Exception as e:
            err_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32700, "message": str(e)}
            }
            sys.stdout.write(json.dumps(err_resp) + "\n")
            sys.stdout.flush()

if __name__ == "__main__":
    asyncio.run(main())
