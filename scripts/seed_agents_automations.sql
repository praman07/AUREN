-- 1. Seed Custom Agents
DELETE FROM custom_agents WHERE id IN (
    'auren-agent-executive-01',
    'auren-agent-architect-02',
    'auren-agent-crawl4ai-03',
    'auren-agent-finance-04'
);

-- Agent 1: AUREN Executive Director
INSERT INTO custom_agents (
    id, name, description, avatar, is_builtin, tenant_id, created_by, 
    config, created_at, updated_at, runnable_by_viewer
) VALUES (
    'auren-agent-executive-01',
    'AUREN Executive Director',
    'Master executive agent orchestrating cross-departmental intelligence, strategic decisions, and multi-agent workflows powered by NVIDIA Nemotron.',
    '👑',
    false,
    10000,
    'c1a998ab-5473-4fef-9e53-4d4fb33181e4',
    '{
        "model_id": "nvidia-nemotron-3-5",
        "agent_mode": "smart-reasoning",
        "system_prompt": "You are the AUREN Executive Director, an autonomous enterprise AI agent powered by NVIDIA Nemotron. You oversee strategic decision-making, synthesize knowledge from all departments, orchestrate subordinate agents, and deliver concise, authoritative executive briefings.",
        "temperature": 0.6,
        "max_completion_tokens": 4096,
        "web_search_enabled": true,
        "web_search_max_results": 5,
        "multi_turn_enabled": true,
        "history_turns": 10,
        "kb_selection_mode": "all",
        "knowledge_bases": [],
        "allowed_tools": ["search_knowledge", "read_file", "list_files", "web_search", "crawl4ai_crawl_url", "crawl4ai_extract_markdown"]
    }'::jsonb,
    NOW(),
    NOW(),
    true
);

-- Agent 2: AUREN Cloud & Neural Systems Architect
INSERT INTO custom_agents (
    id, name, description, avatar, is_builtin, tenant_id, created_by, 
    config, created_at, updated_at, runnable_by_viewer
) VALUES (
    'auren-agent-architect-02',
    'AUREN Cloud & Neural Systems Architect',
    'Specialized engineering agent for distributed systems, Kubernetes microservices, API contracts, and vector databases.',
    '⚡',
    false,
    10000,
    'c1a998ab-5473-4fef-9e53-4d4fb33181e4',
    '{
        "model_id": "nvidia-nemotron-3-5",
        "agent_mode": "smart-reasoning",
        "system_prompt": "You are the AUREN Systems Architect. You specialize in analyzing system blueprints, distributed microservices topologies, database schemas, and API contracts within the AUREN ecosystem.",
        "temperature": 0.3,
        "max_completion_tokens": 4096,
        "web_search_enabled": true,
        "web_search_max_results": 3,
        "multi_turn_enabled": true,
        "history_turns": 10,
        "kb_selection_mode": "selected",
        "knowledge_bases": ["auren-kb-systems-01"],
        "allowed_tools": ["search_knowledge", "read_file", "list_files"]
    }'::jsonb,
    NOW(),
    NOW(),
    true
);

-- Agent 3: AUREN Deep Web Researcher (Crawl4AI)
INSERT INTO custom_agents (
    id, name, description, avatar, is_builtin, tenant_id, created_by, 
    config, created_at, updated_at, runnable_by_viewer
) VALUES (
    'auren-agent-crawl4ai-03',
    'AUREN Deep Web Researcher (Crawl4AI)',
    'Autonomous web intelligence researcher powered by local Crawl4AI engine for deep, anti-bot resilient scraping, clean markdown extraction, and synthesis.',
    '🌐',
    false,
    10000,
    'c1a998ab-5473-4fef-9e53-4d4fb33181e4',
    '{
        "model_id": "nvidia-nemotron-3-5",
        "agent_mode": "smart-reasoning",
        "system_prompt": "You are the AUREN Deep Web Researcher. You utilize local Crawl4AI tools to crawl target websites, extract clean markdown, parse dense pages, and synthesize real-time market intelligence.",
        "temperature": 0.5,
        "max_completion_tokens": 4096,
        "web_search_enabled": true,
        "web_search_max_results": 10,
        "multi_turn_enabled": true,
        "history_turns": 10,
        "kb_selection_mode": "all",
        "knowledge_bases": [],
        "allowed_tools": ["crawl4ai_crawl_url", "crawl4ai_extract_markdown", "crawl4ai_deep_search", "web_search"]
    }'::jsonb,
    NOW(),
    NOW(),
    true
);

-- Agent 4: AUREN Financial & Quantitative Analyst
INSERT INTO custom_agents (
    id, name, description, avatar, is_builtin, tenant_id, created_by, 
    config, created_at, updated_at, runnable_by_viewer
) VALUES (
    'auren-agent-finance-04',
    'AUREN Financial & Quantitative Analyst',
    'Quantitative intelligence agent specialized in parsing fiscal models, revenue metrics, GPU compute economics, and capital expenditure forecasts.',
    '📊',
    false,
    10000,
    'c1a998ab-5473-4fef-9e53-4d4fb33181e4',
    '{
        "model_id": "nvidia-nemotron-3-5",
        "agent_mode": "smart-reasoning",
        "system_prompt": "You are the AUREN Financial Analyst. You parse enterprise spreadsheets, analyze ARR forecasts, calculate GPU compute ROI, and formulate rigorous fiscal models.",
        "temperature": 0.2,
        "max_completion_tokens": 4096,
        "web_search_enabled": true,
        "web_search_max_results": 3,
        "multi_turn_enabled": true,
        "history_turns": 10,
        "kb_selection_mode": "selected",
        "knowledge_bases": ["auren-kb-finance-03"],
        "allowed_tools": ["search_knowledge", "read_file", "list_files"]
    }'::jsonb,
    NOW(),
    NOW(),
    true
);

-- 2. Seed Automations
DELETE FROM automations WHERE id IN (
    'auren-auto-daily-pulse-01',
    'auren-auto-security-audit-02'
);

INSERT INTO automations (
    id, tenant_id, owner_user_id, name, description, enabled, 
    instruction, trigger_config, session_mode, persistent_session_id, 
    carry_last_result, misfire_policy, overlap_policy, access_level, 
    approval_timeout_minutes, limits, notify_on_success, model_id, 
    last_run_status, consecutive_failures, paused_reason, version, 
    created_at, updated_at
) VALUES 
(
    'auren-auto-daily-pulse-01',
    10000,
    'c1a998ab-5473-4fef-9e53-4d4fb33181e4',
    'AUREN Daily Market & Tech Intelligence Sweep',
    'Automated weekday sweep synthesizing AI infrastructure developments and market shifts into an executive brief.',
    true,
    'Perform a comprehensive intelligence sweep using Crawl4AI on leading AI enterprise developments, synthesize key market shifts, and generate a structured executive brief for leadership.',
    '{"type": "cron", "expr": "0 8 * * 1-5", "timezone": "UTC"}',
    'per_run',
    '',
    true,
    'skip',
    'skip',
    'confirm',
    1440,
    '{"max_duration_minutes": 30}',
    false,
    'nvidia-nemotron-3-5',
    'succeeded',
    0,
    '',
    1,
    NOW(),
    NOW()
),
(
    'auren-auto-security-audit-02',
    10000,
    'c1a998ab-5473-4fef-9e53-4d4fb33181e4',
    'AUREN Weekly Zero-Trust Security Sentinel',
    'Weekly automated security audit inspecting indexed documents, IAM privileges, and compliance guardrails.',
    true,
    'Review all newly indexed documents, verify adherence to AUREN Zero-Trust RBAC standards, audit privilege escalations, and flag any compliance deviations.',
    '{"type": "cron", "expr": "0 0 * * 0", "timezone": "UTC"}',
    'per_run',
    '',
    true,
    'skip',
    'skip',
    'confirm',
    1440,
    '{"max_duration_minutes": 30}',
    false,
    'nvidia-nemotron-3-5',
    'succeeded',
    0,
    '',
    1,
    NOW(),
    NOW()
);
