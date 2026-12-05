#!/usr/bin/env python3
"""
AUREN Local Crawl4AI CLI Runner
Provides fast CLI and library access to Crawl4AI for autonomous agents.
"""
import sys
import asyncio
import json
import argparse
from crawl4ai import AsyncWebCrawler, CrawlerRunConfig, CacheMode

async def crawl(url, output_file=None, css_selector=None, bypass_cache=True, json_output=False):
    config = CrawlerRunConfig(
        cache_mode=CacheMode.BYPASS if bypass_cache else CacheMode.ENABLED,
        css_selector=css_selector,
        page_timeout=30000,
        verbose=False
    )
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url=url, config=config)
        if not result.success:
            print(f"Error crawling {url}: {result.error_message}", file=sys.stderr)
            sys.exit(1)
        
        output = {
            "url": url,
            "status_code": result.status_code,
            "title": (result.metadata or {}).get("title", ""),
            "markdown": result.markdown,
            "links": (result.links or {}).get("internal", []) + (result.links or {}).get("external", []),
            "media": result.media
        }
        
        if output_file:
            with open(output_file, "w", encoding="utf-8") as f:
                f.write(json.dumps(output, indent=2) if json_output else result.markdown)
            print(f"Successfully saved output to {output_file}")
        elif json_output:
            print(json.dumps(output, indent=2))
        else:
            print(result.markdown)

def main():
    parser = argparse.ArgumentParser(description="AUREN Local Crawl4AI Scraper")
    parser.add_argument("url", help="URL to crawl")
    parser.add_argument("-o", "--output", help="Save output to file")
    parser.add_argument("-s", "--selector", help="CSS selector to scope extraction")
    parser.add_argument("--json", action="store_true", help="Output full JSON result")
    
    args = parser.parse_args()
    asyncio.run(crawl(args.url, args.output, args.selector, json_output=args.json))

if __name__ == "__main__":
    main()
