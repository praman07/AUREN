import os
import yaml
import subprocess

NV_API_KEY = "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"
CONFIG_DIR = "/mnt/c/Users/HomePC/Auren V2/AUREN/config"

# 1. Update builtin_agents.yaml
agents_path = os.path.join(CONFIG_DIR, "builtin_agents.yaml")
with open(agents_path, "r", encoding="utf-8") as f:
    agents_data = yaml.safe_load(f)

for agent in agents_data.get("builtin_agents", []):
    cfg = agent.setdefault("config", {})
    cfg["model_id"] = "nvidia-nemotron-3-5"
    if cfg.get("agent_mode") == "smart-reasoning":
        cfg["rerank_model_id"] = "nvidia-rerank-qa"
    # Filter out wiki tools
    if "allowed_tools" in cfg:
        cfg["allowed_tools"] = [t for t in cfg["allowed_tools"] if not t.startswith("wiki_")]

with open(agents_path, "w", encoding="utf-8") as f:
    yaml.dump(agents_data, f, allow_unicode=True, sort_keys=False)
print("Updated builtin_agents.yaml")

# 2. Update builtin_models.yaml
models_path = os.path.join(CONFIG_DIR, "builtin_models.yaml")
with open(models_path, "r", encoding="utf-8") as f:
    models_data = yaml.safe_load(f)

# Check if nvidia-rerank-qa already exists
has_rerank = any(m.get("id") == "nvidia-rerank-qa" for m in models_data.get("builtin_models", []))
if not has_rerank:
    rerank_entry = {
        "id": "nvidia-rerank-qa",
        "name": "nvidia/rerank-qa-mistral-4b",
        "type": "Rerank",
        "source": "remote",
        "is_default": True,
        "parameters": {
            "base_url": "https://integrate.api.nvidia.com/v1",
            "api_key": "${NVIDIA_API_KEY}",
            "provider": "nvidia"
        }
    }
    models_data.setdefault("builtin_models", []).insert(3, rerank_entry)
    with open(models_path, "w", encoding="utf-8") as f:
        yaml.dump(models_data, f, allow_unicode=True, sort_keys=False)
    print("Added nvidia-rerank-qa to builtin_models.yaml")

# 3. Apply to PostgreSQL
sql_statements = f"""
-- 1. Insert/Update Rerank Model
INSERT INTO models (id, name, type, source, tenant_id, is_default, parameters, created_at, updated_at)
VALUES (
  'nvidia-rerank-qa',
  'nvidia/rerank-qa-mistral-4b',
  'Rerank',
  'remote',
  10000,
  true,
  '{{"base_url":"https://integrate.api.nvidia.com/v1","api_key":"{NV_API_KEY}","provider":"nvidia"}}'::jsonb,
  NOW(),
  NOW()
) ON CONFLICT (id) DO UPDATE SET is_default = true, parameters = EXCLUDED.parameters;

-- 2. Update default_settings on tenant 10000
UPDATE tenants SET default_settings = '{{
  "chat_model_id": "nvidia-nemotron-3-5",
  "utility_model_id": "nvidia-nemotron-3-5",
  "embedding_model_id": "nvidia-embedding-nemotron",
  "vlm_model_id": "nvidia-vllm-nemotron",
  "rerank_model_id": "nvidia-rerank-qa"
}}'::jsonb WHERE id = 10000;

-- 3. Insert/Update Built-in Agents in custom_agents table for tenant 10000
INSERT INTO custom_agents (id, name, description, avatar, is_builtin, tenant_id, created_by, config, created_at, updated_at, runnable_by_viewer)
VALUES
(
  'builtin-quick-answer',
  'Quick Answer',
  'Knowledge base RAG Q&A for fast and accurate answers powered by NVIDIA Nemotron',
  '',
  true,
  10000,
  'auren-user-admin-001',
  '{{"model_id": "nvidia-nemotron-3-5", "agent_mode": "quick-answer", "temperature": 0.7, "multi_turn_enabled": true, "web_search_enabled": true, "kb_selection_mode": "all", "faq_priority_enabled": true}}'::jsonb,
  NOW(),
  NOW(),
  true
),
(
  'builtin-smart-reasoning',
  'Smart Reasoning',
  'ReAct reasoning framework with multi-step thinking and tool calling powered by NVIDIA Nemotron',
  '',
  true,
  10000,
  'auren-user-admin-001',
  '{{"model_id": "nvidia-nemotron-3-5", "rerank_model_id": "nvidia-rerank-qa", "agent_mode": "smart-reasoning", "agent_type": "rag-qa", "temperature": 0.7, "max_iterations": 50, "multi_turn_enabled": true, "web_search_enabled": true, "kb_selection_mode": "all", "allowed_tools": ["search_knowledge", "read_document", "list_documents", "query_knowledge_graph", "ask_user", "crawl4ai_crawl_url", "crawl4ai_extract_markdown"]}}'::jsonb,
  NOW(),
  NOW(),
  true
),
(
  'builtin-data-analyst',
  'Data Analyst',
  'Professional data analysis agent with SQL query and statistical analysis for CSV/Excel files',
  '📊',
  true,
  10000,
  'auren-user-admin-001',
  '{{"model_id": "nvidia-nemotron-3-5", "rerank_model_id": "nvidia-rerank-qa", "agent_mode": "smart-reasoning", "agent_type": "data-analysis", "temperature": 0.3, "max_iterations": 30, "multi_turn_enabled": true, "web_search_enabled": false, "kb_selection_mode": "all", "allowed_tools": ["data_schema", "data_analysis", "ask_user"]}}'::jsonb,
  NOW(),
  NOW(),
  true
)
ON CONFLICT (id, tenant_id) DO UPDATE SET config = EXCLUDED.config, is_builtin = true, name = EXCLUDED.name, description = EXCLUDED.description;
"""

subprocess.run(["docker", "exec", "-i", "AUREN-postgres", "psql", "-U", "postgres", "-d", "AUREN"], input=sql_statements.encode("utf-8"), check=True)
print("Applied database updates successfully!")

# 4. Stream updated configs into AUREN-app container
with open(agents_path, "rb") as f:
    agents_bytes = f.read()
subprocess.run(["docker", "exec", "-i", "AUREN-app", "sh", "-c", "cat > /app/config/builtin_agents.yaml"], input=agents_bytes, check=True)

with open(models_path, "rb") as f:
    models_bytes = f.read()
subprocess.run(["docker", "exec", "-i", "AUREN-app", "sh", "-c", "cat > /app/config/builtin_models.yaml"], input=models_bytes, check=True)
print("Streamed configs into AUREN-app container")

# 5. Restart AUREN-app
subprocess.run(["docker", "restart", "AUREN-app"], check=True)
print("Restarted AUREN-app container!")
