-- 1. Insert Crawl4AI MCP Service
DELETE FROM mcp_metadata WHERE service_id = 'auren-mcp-crawl4ai-01';
DELETE FROM mcp_services WHERE id = 'auren-mcp-crawl4ai-01';

INSERT INTO mcp_services (
    id, tenant_id, name, description, enabled, transport_type, 
    headers, auth_config, advanced_config, stdio_config, env_vars, 
    is_builtin, usage_instructions, created_at, updated_at
) VALUES (
    'auren-mcp-crawl4ai-01',
    10000,
    'Crawl4AI Local Web Scraper',
    'Local headless web crawler and clean markdown extraction engine for autonomous agent intelligence gathering.',
    true,
    'stdio',
    '{}'::jsonb,
    null,
    '{"timeout_seconds": 60}'::jsonb,
    '{"command": "/usr/local/bin/python3", "args": ["/mnt/c/Users/HomePC/Auren V2/WeKnora/scripts/crawl4ai_mcp.py"]}'::jsonb,
    '{}'::jsonb,
    true,
    'Use crawl4ai_crawl_url to scrape live websites into clean markdown, or crawl4ai_extract_markdown for clean article text.',
    NOW(),
    NOW()
);

-- 2. Insert Crawl4AI MCP Metadata (Tools Catalog)
INSERT INTO mcp_metadata (
    tenant_id, service_id, principal, config_fingerprint, tools, 
    instructions, server_name, server_version, server_description, synced_at
) VALUES (
    10000,
    'auren-mcp-crawl4ai-01',
    '',
    'crawl4ai-fingerprint-v1',
    '[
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
    ]'::jsonb,
    'Local Crawl4AI web extraction tools for real-time web scraping and research.',
    'crawl4ai-local',
    '0.9.6',
    'Crawl4AI Local MCP Server',
    NOW()
);

-- 3. Seed Skills Catalog with Crawl4AI
DELETE FROM tenant_skills WHERE id = 'skill-crawl4ai-01';
DELETE FROM tenant_skill_catalog WHERE id = 'catalog-crawl4ai-01';

INSERT INTO tenant_skill_catalog (
    id, tenant_id, name, version, description, instructions, 
    bundle_ref, bundle_sha256, created_at, updated_at
) VALUES (
    'catalog-crawl4ai-01',
    10000,
    'crawl4ai',
    '0.9.6',
    'Local headless web crawler and clean markdown extraction engine for autonomous agent intelligence gathering.',
    'Use crawl4ai to crawl websites and extract clean Markdown. Can be invoked from shell (crawl4ai <url>) or via Python AsyncWebCrawler.',
    'local://scripts/crawl4ai_cli.py',
    'auren-crawl4ai-sha256-verified',
    NOW(),
    NOW()
);

INSERT INTO tenant_skills (
    id, tenant_id, sandbox_config_id, name, version, description, 
    instructions, enabled, status, catalog_id, created_at, updated_at
) VALUES (
    'skill-crawl4ai-01',
    10000,
    '-',
    'crawl4ai',
    '0.9.6',
    'Local headless web crawler and clean markdown extraction engine for autonomous agent intelligence gathering.',
    'Use crawl4ai to crawl websites and extract clean Markdown. Can be invoked from shell (crawl4ai <url>) or via Python AsyncWebCrawler.',
    true,
    'ready',
    'catalog-crawl4ai-01',
    NOW(),
    NOW()
);
