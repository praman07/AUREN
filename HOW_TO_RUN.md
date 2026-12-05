# AUREN — Enterprise Intelligence Platform: How to Run Guide

Welcome to **AUREN**, an enterprise-grade autonomous intelligence platform powered by Neural RAG, ReAct reasoning agents, local Crawl4AI web extraction, and NVIDIA Nemotron foundation models.

---

## 1. Quick Start (Run in 1 Click)

### Option A: Using the Windows Launcher Script
Double-click `run_auren.bat` or execute in PowerShell:
```powershell
.\run_auren.ps1
```
This automatically boots all 5 core containers in WSL, performs health verification, and opens `http://localhost/login` in your default browser.

### Option B: Using WSL Terminal Directly
Open your terminal in the project directory:
```bash
wsl -d nod-8111614246bc
cd "/mnt/c/Users/HomePC/Auren V2/AUREN"
docker compose up -d
```

---

## 2. Platform Access Endpoints

Once started, the platform is immediately accessible at:

| Service | URL | Description |
| :--- | :--- | :--- |
| **AUREN Web Application** | [http://localhost](http://localhost) | Primary UI with Electric Blue theme (`#0052D9`), neural `/login`, KBs, Agents & Automations |
| **AUREN API Backend** | [http://localhost:8088](http://localhost:8088) | REST API & SSE streaming endpoints (`/health` returns `{"status":"ok"}`) |
| **Docreader Engine** | `localhost:50051` | High-performance document parsing service (PDF, DOCX, XLSX, images) |
| **PostgreSQL 17** | `localhost:5432` | Primary database with pgvector, BM25 keyword index, and ParadeDB |
| **Redis Cache** | `localhost:6379` | Fast session storage, distributed locks, and agent messaging |

---

## 3. Pre-Configured Enterprise RBAC Accounts

AUREN is pre-seeded with a complete organization (`AUREN Global Technologies`) and enterprise workspace (`AUREN Enterprise Workspace`, Tenant ID: `10000`).

You can sign in with any of the following pre-configured role accounts:

| Role | Username | Email Address | Password | Permissions & Scope |
| :--- | :--- | :--- | :--- | :--- |
| **Owner** | `praman` | `pramanbhogal13@gmail.com` | `AurenAdmin2026!` | Full platform owner authority, workspace management, invite governance |
| **Executive Admin** | `auren_admin` | `admin@auren.ai` | `AurenAdmin2026!` | Workspace administration, model configuration, agent scheduling |
| **Lead Architect** | `marcus_architect` | `architect@auren.ai` | `AurenArchitect2026!` | Contributor: RAG pipeline design, document uploads, system prompts |
| **Senior Analyst** | `elena_analyst` | `analyst@auren.ai` | `AurenAnalyst2026!` | Contributor: Financial modeling, quantitative analysis, data queries |
| **Security Auditor** | `sophia_auditor` | `auditor@auren.ai` | `AurenAuditor2026!` | Viewer: Read-only access to audit logs, knowledge bases, and reports |

---

## 4. Default AI Models (NVIDIA Nemotron)

AUREN uses **NVIDIA Nemotron** as its default core intelligence engine across reasoning, embeddings, and vision:

- **Chat & Multi-Step Reasoning**: `nvidia/nemotron-3.5-lightning-30b-a3b`
  - High-throughput reasoning and tool invocation
- **Vector Embeddings**: `nvidia/nemotron-3.5-embed-1b`
  - 2048-dimensional dense semantic vectors for enterprise RAG
- **Multimodal & Vision (VLLM)**: `nvidia/nemotron-3.5-super-vl-120b-a12b`
  - Visual diagram parsing, document layout recognition, and chart extraction
- **API Key**: Configured in `config/builtin_models.yaml` using NVIDIA API:
  ```
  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
  ```
- **Additional Models**: 19 total unlocked provider configurations (OpenAI, Anthropic, Gemini, DeepSeek, OpenRouter, Cohere, SiliconFlow).

---

## 5. Local Crawl4AI Web Extraction Engine

AUREN completely replaces legacy cloud scrapers with **Crawl4AI v0.9.6** running headless Chromium locally inside WSL.

### CLI Usage:
Extract clean markdown from any URL directly in WSL:
```bash
crawl4ai https://example.com          # Markdown output
crawl4ai https://example.com --json   # Structured JSON output (title, links, media, markdown)
```

### MCP Tool Integration:
Available to AUREN autonomous agents via stdio MCP:
- `crawl4ai_crawl_url`: Full headless browser crawl
- `crawl4ai_extract_markdown`: Content extraction with CSS selectors
- `crawl4ai_deep_search`: Real-time web intelligence sweep

---

## 6. Pre-Seeded Knowledge Bases & Multi-Format Documents

AUREN includes 4 operational enterprise Knowledge Bases with real multi-format files:

1. **AUREN Core Systems & Neural RAG Architecture** (`auren-kb-systems-01`)
   - `auren_rag_architecture_spec.pdf` (PDF technical specification)
   - `auren_distributed_cluster_guide.docx` (Word DOCX infrastructure runbook)
   - `auren_platform_endpoints.json` (Structured JSON API schemas)
2. **AUREN Information Security & Zero-Trust Governance** (`auren-kb-security-02`)
   - `auren_zero_trust_security_policy.md` (Markdown security standards)
   - `auren_incident_response_runbook.txt` (Plain text incident response playbook)
3. **AUREN Financial Modeling & Market Intelligence** (`auren-kb-finance-03`)
   - `auren_enterprise_financial_model_2026.xlsx` (Excel quantitative spreadsheet)
4. **AUREN Executive Knowledge Base** (`cf722890-8c5c-415c-9ebd-5ec88f512e14`)
   - Executive strategy briefings and board documents.

---

## 7. Autonomous Agents & Scheduled Automations

### Seeded Custom Agents
- **AUREN Executive Director**: Strategic orchestration and multi-agent synthesis.
- **AUREN Cloud & Neural Systems Architect**: Infrastructure, security, and deployment reasoning.
- **AUREN Deep Web Researcher (Crawl4AI)**: Autonomous web scraper using local Crawl4AI.
- **AUREN Financial & Quantitative Analyst**: Excel financial model parsing and forecasting.
- **AUREN Assistant**: Platform companion for setup and task delegation.

### Scheduled Automations
- **AUREN Daily Market & Tech Intelligence Pulse**: Daily automated web sweep at 08:00 UTC (`0 8 * * *`).
- **AUREN Weekly Zero-Trust Security Sentinel**: Weekly security audit every Monday at 02:00 UTC (`0 2 * * 1`).

---

## 8. Common Maintenance Commands

All commands can be run from Windows PowerShell or WSL terminal:

### Check Health & Status
```powershell
# From Windows PowerShell
curl.exe -s http://localhost:8088/health
wsl -d nod-8111614246bc docker ps --filter "name=AUREN"
```

### Restart All Services
```powershell
# From Windows PowerShell
wsl -d nod-8111614246bc bash -c "cd '/mnt/c/Users/HomePC/Auren V2/AUREN' && docker compose restart"
```

### Stop All Services
```powershell
# From Windows PowerShell
wsl -d nod-8111614246bc bash -c "cd '/mnt/c/Users/HomePC/Auren V2/AUREN' && docker compose down"
```

### View Live Container Logs
```powershell
# App backend logs
wsl -d nod-8111614246bc docker logs -f --tail 50 AUREN-app

# Frontend Nginx logs
wsl -d nod-8111614246bc docker logs -f --tail 50 AUREN-frontend
```

---

## 9. Verification & Testing Scripts

The repository includes pre-built automated test scripts located in `scripts/`:

```bash
# In WSL:
cd "/mnt/c/Users/HomePC/Auren V2/AUREN"

# Run complete system verification (logins, models, KBs, agents, Crawl4AI)
python3 scripts/verify_all_systems.py

# Test NVIDIA Nemotron chat inference
python3 scripts/test_live_chat.py

# Test Neural RAG query against seeded knowledge bases
python3 scripts/test_live_rag.py
```
