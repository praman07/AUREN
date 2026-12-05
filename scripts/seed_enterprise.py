#!/usr/bin/env python3
"""
AUREN Enterprise-Wide Data Seeding Framework
Idempotent, reproducible, and safe for existing owner/tenant records.
Supports --dry-run mode.
"""
import argparse
import hashlib
import json
import os
import random
import subprocess
import sys
import time
import urllib.error
import urllib.request
import uuid
from datetime import datetime, timedelta, timezone

API_BASE = os.environ.get("AUREN_API_BASE", "http://localhost:8088/api/v1")
OWNER_EMAIL = os.environ.get("AUREN_OWNER_EMAIL", "pramanbhogal13@gmail.com")
OWNER_PASSWORD = os.environ.get("AUREN_OWNER_PASSWORD", "AurenAdmin2026!")
TENANT_ID = 10000
OWNER_ID = "c1a998ab-5473-4fef-9e53-4d4fb33181e4"

SYNTH_DOCS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "docs",
    "synthetic_enterprise",
)


def det_uuid(namespace: str, key: str) -> str:
    return str(uuid.uuid5(uuid.NAMESPACE_DNS, f"auren.{namespace}.{key}"))


def run_psql(sql: str, dry_run: bool = False) -> str:
    if dry_run:
        return "[DRY-RUN]"
    cmd = [
        "wsl",
        "-d",
        "nod-8111614246bc",
        "docker",
        "exec",
        "-i",
        "auren-postgres",
        "psql",
        "-U",
        "postgres",
        "-d",
        "WeKnora",
        "-v",
        "ON_ERROR_STOP=1",
        "-t",
        "-A",
    ]
    proc = subprocess.run(cmd, input=sql.encode("utf-8"), capture_output=True)
    if proc.returncode != 0:
        raise RuntimeError(f"psql failed: {proc.stderr.decode('utf-8', errors='ignore')}")
    return proc.stdout.decode("utf-8", errors="ignore").strip()


def api_request(method: str, path: str, token: str = None, body: dict = None):
    url = f"{API_BASE}{path}"
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="ignore")
        return {"success": False, "status": e.code, "error": err_body}


def upload_file_api(kb_id: str, filepath: str, token: str):
    boundary = f"----AurenSeed{uuid.uuid4().hex}"
    filename = os.path.basename(filepath)
    with open(filepath, "rb") as f:
        file_bytes = f.read()
    lines = [
        f"--{boundary}".encode(),
        f'Content-Disposition: form-data; name="file"; filename="{filename}"'.encode(),
        b"Content-Type: application/octet-stream",
        b"",
        file_bytes,
        f"--{boundary}--".encode(),
        b"",
    ]
    body = b"\r\n".join(lines)
    url = f"{API_BASE}/knowledge-bases/{kb_id}/knowledge/file"
    req = urllib.request.Request(
        url,
        data=body,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": f"multipart/form-data; boundary={boundary}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return {"success": False, "status": e.code, "error": e.read().decode("utf-8", errors="ignore")}


def login_owner() -> str:
    res = api_request("POST", "/auth/login", body={"email": OWNER_EMAIL, "password": OWNER_PASSWORD})
    token = res.get("token") or (res.get("data") or {}).get("token")
    if not token:
        raise RuntimeError(f"Failed to login as {OWNER_EMAIL}: {res}")
    return token


def ensure_synthetic_docs() -> list:
    os.makedirs(SYNTH_DOCS_DIR, exist_ok=True)
    specs = [
        ("01_corporate_strategy_2026.md", "Corporate Strategy & Executive Intelligence",
         "# AUREN Global Technologies — 2026–2028 Corporate Strategy\n\n> **[SYNTHETIC DEMONSTRATION MATERIAL]**\n\n## Executive Summary\nAUREN Global Technologies is scaling its enterprise intelligence platform across four core verticals: Financial Intelligence, Zero-Trust Security, Autonomous Agent Orchestration, and Hybrid RAG Knowledge Systems.\n\n## Strategic Pillars\n1. **Multi-Tenant Isolation**: Strict tenant-level RBAC and encrypted vector stores.\n2. **Hybrid Retrieval**: Combining pgvector semantic search with BM25 lexical ranking.\n3. **Autonomous Workflows**: Scheduled intelligence pulses and human-in-the-loop approvals.\n"),
        ("02_enterprise_architecture_spec.md", "Enterprise Architecture & Infrastructure",
         "# Enterprise Architecture & Infrastructure Specification\n\n> **[SYNTHETIC DEMONSTRATION MATERIAL]**\n\n## Core Services\n- **API Gateway & Core**: Go (Gin) on port 8088.\n- **Frontend**: Vue 3 + TypeScript + TDesign served via Nginx.\n- **Database**: PostgreSQL 16 with `pgvector` and `PostGIS`.\n- **Document Pipeline**: Python `docreader` service for PDF, DOCX, XLSX, CSV, Markdown, and JSON.\n- **Queue**: Redis + Asynq for asynchronous chunking and embedding.\n"),
        ("03_zero_trust_security_policy.md", "Cybersecurity & Zero Trust",
         "# Zero-Trust Security & Access Governance Policy\n\n> **[SYNTHETIC DEMONSTRATION MATERIAL]**\n\n## Principles\n- Never trust, always verify every API request via JWT and tenant RBAC guards.\n- All API keys and credentials are stored hashed or encrypted; plaintext secrets are never logged.\n- Audit logs record all authentication, knowledge base, agent, and admin mutations.\n"),
        ("04_ai_research_rag_benchmark.md", "AI Research & Machine Learning",
         "# Hybrid RAG & Embedding Model Evaluation Report\n\n> **[SYNTHETIC DEMONSTRATION MATERIAL]**\n\n## Methodology\nWe evaluated dense vector retrieval (pgvector cosine similarity) against hybrid RRF (Reciprocal Rank Fusion) across 1,200 enterprise queries.\n\n## Findings\n- Hybrid RRF improved top-5 recall by 18.4% on technical architecture documents.\n- Chunk size of 512 tokens with 64-token overlap yielded optimal context density.\n"),
        ("05_financial_intelligence_q3.md", "Financial Intelligence & Market Research",
         "# Q3 Financial Intelligence & Market Outlook\n\n> **[SYNTHETIC DEMONSTRATION MATERIAL]**\n\n## Key Metrics\n- Enterprise ARR grew 34% YoY driven by regulated financial and cybersecurity deployments.\n- Gross margin on inference workloads improved to 71% following local vLLM/Ollama routing.\n"),
        ("06_operations_runbook_dr.md", "Operations & Business Continuity",
         "# Operations & Disaster Recovery Runbook\n\n> **[SYNTHETIC DEMONSTRATION MATERIAL]**\n\n## Backup & Recovery\n- PostgreSQL WAL archiving runs every 15 minutes.\n- RPO target: 15 minutes; RTO target: 30 minutes for containerized `auren-app` and `auren-postgres`.\n"),
    ]
    paths = []
    for fname, kb_name, content in specs:
        p = os.path.join(SYNTH_DOCS_DIR, fname)
        with open(p, "w", encoding="utf-8") as f:
            f.write(content)
        paths.append((p, kb_name))
    return paths


def main():
    parser = argparse.ArgumentParser(description="AUREN Enterprise Seeder")
    parser.add_argument("--dry-run", action="store_true", help="Print actions without modifying DB or API")
    args = parser.parse_args()

    print(f"=== AUREN Enterprise Seeder (dry_run={args.dry_run}) ===")
    token = login_owner()
    print("[OK] Authenticated as owner:", OWNER_EMAIL)

    # 1. Organizations
    orgs = [
        ("AUREN Global Technologies", "Core enterprise technology and platform operations."),
        ("AUREN Financial Intelligence", "Quantitative research, risk analytics, and market intelligence."),
        ("AUREN Research & Innovation", "Applied AI, RAG architectures, and agentic systems."),
        ("AUREN Enterprise Security", "Zero-trust governance, threat intelligence, and compliance."),
    ]
    org_sql = []
    for name, desc in orgs:
        oid = det_uuid("org", name)
        code = hashlib.sha1(name.encode()).hexdigest()[:8].upper()
        org_sql.append(
            f"INSERT INTO organizations (id, name, description, owner_id, owner_tenant_id, invite_code, created_at, updated_at) "
            f"VALUES ('{oid}', '{name}', '{desc}', '{OWNER_ID}', {TENANT_ID}, '{code}', NOW() - INTERVAL '180 days', NOW()) "
            f"ON CONFLICT (id) DO NOTHING;"
        )
        org_sql.append(
            f"INSERT INTO organization_tenant_members (organization_id, tenant_id, role, joined_at) "
            f"VALUES ('{oid}', {TENANT_ID}, 'owner', NOW() - INTERVAL '180 days') "
            f"ON CONFLICT DO NOTHING;"
        )
    run_psql("\n".join(org_sql), args.dry_run)
    print(f"[OK] Organizations seeded/verified: {len(orgs)}")

    # 2. Enterprise Users (26 additional users)
    depts = [
        ("Sarah", "Chen", "VP of Engineering", "Engineering"),
        ("David", "Kowalski", "Principal Security Architect", "Cybersecurity"),
        ("Priya", "Nair", "Lead AI Researcher", "AI Research"),
        ("James", "Whitaker", "Chief Financial Analyst", "Finance"),
        ("Maya", "Lin", "Director of Product", "Product Management"),
        ("Carlos", "Mendez", "Staff Infrastructure Engineer", "Infrastructure"),
        ("Hannah", "Abbott", "Compliance Officer", "Legal & Compliance"),
        ("Liam", "OConnor", "Data Platform Lead", "Business Intelligence"),
        ("Amara", "Okafor", "Operations Director", "Operations"),
        ("Noah", "Feldman", "HR Technology Lead", "Human Resources"),
        ("Sofia", "Rossi", "MLOps Engineer", "AI Research"),
        ("Ethan", "Brooks", "Cloud Security Engineer", "Cybersecurity"),
        ("Zara", "Patel", "Senior Backend Engineer", "Engineering"),
        ("Lucas", "Weber", "Quantitative Analyst", "Finance"),
        ("Chloe", "Dubois", "Knowledge Architect", "Product Management"),
        ("Aiden", "Kim", "Site Reliability Engineer", "Infrastructure"),
        ("Nadia", "Hassan", "Privacy Counsel", "Legal & Compliance"),
        ("Oliver", "Grant", "BI Solutions Architect", "Business Intelligence"),
        ("Mei", "Tanaka", "Incident Commander", "Operations"),
        ("Leo", "Fernandez", "Talent Analytics Lead", "Human Resources"),
    ]
    # Reuse existing bcrypt hash from admin@auren.ai so no plaintext/weak hashes are used
    pw_hash = run_psql("SELECT password_hash FROM users WHERE email='pramanbhogal13@gmail.com' LIMIT 1;", args.dry_run)
    if args.dry_run:
        pw_hash = "$2a$10$dryrunhash"
    user_sql = []
    for first, last, title, dept in depts:
        uname = f"{first.lower()}.{last.lower()}"
        email = f"{uname}@example.com"
        uid = det_uuid("user", email)
        user_sql.append(
            f"INSERT INTO users (id, username, email, password_hash, tenant_id, is_active, can_access_all_tenants, created_at, updated_at) "
            f"VALUES ('{uid}', '{uname}', '{email}', '{pw_hash}', {TENANT_ID}, true, false, NOW() - INTERVAL '90 days', NOW()) "
            f"ON CONFLICT (id) DO NOTHING;"
        )
        user_sql.append(
            f"INSERT INTO tenant_members (tenant_id, user_id, role, created_at, updated_at) "
            f"VALUES ({TENANT_ID}, '{uid}', 'member', NOW() - INTERVAL '90 days', NOW()) "
            f"ON CONFLICT DO NOTHING;"
        )
    run_psql("\n".join(user_sql), args.dry_run)
    print(f"[OK] Enterprise users seeded/verified: {len(depts)}")

    # 3. Knowledge Bases via API
    kb_defs = [
        ("Corporate Strategy & Executive Intelligence", "Executive briefings, annual plans, and strategic roadmaps."),
        ("Enterprise Architecture & Infrastructure", "System specifications, deployment guides, and network topology."),
        ("AI Research & Machine Learning", "RAG benchmarks, embedding evaluations, and agent orchestration."),
        ("Cybersecurity & Zero Trust", "Security policies, threat models, and incident response playbooks."),
        ("Financial Intelligence & Market Research", "Quarterly financial reports, forecasts, and market analysis."),
        ("Product Documentation & Engineering", "API specs, RFCs, and engineering standards."),
        ("Legal & Regulatory Compliance", "Privacy policies, SOC2/ISO27001 controls, and audit frameworks."),
        ("Operations & Business Continuity", "SOPs, disaster recovery plans, and SLA reports."),
    ]
    existing_kbs = {}
    if not args.dry_run:
        kb_list = api_request("GET", "/knowledge-bases", token=token)
        for kb in (kb_list.get("data") or []):
            existing_kbs[kb.get("name")] = kb.get("id")

    # Get default embedding/chat model IDs from existing KB
    model_ids = run_psql("SELECT COALESCE(embedding_model_id,''), COALESCE(summary_model_id,'') FROM knowledge_bases LIMIT 1;", args.dry_run)
    emb_id, sum_id = ("", "")
    if "|" in model_ids:
        emb_id, sum_id = model_ids.split("|", 1)

    for name, desc in kb_defs:
        if name in existing_kbs:
            continue
        if args.dry_run:
            existing_kbs[name] = det_uuid("kb", name)
            continue
        payload = {"name": name, "description": desc}
        if emb_id:
            payload["embedding_model_id"] = emb_id
        if sum_id:
            payload["summary_model_id"] = sum_id
        res = api_request("POST", "/knowledge-bases", token=token, body=payload)
        kb_id = (res.get("data") or {}).get("id")
        if kb_id:
            existing_kbs[name] = kb_id
    print(f"[OK] Knowledge bases ready: {len(existing_kbs)}")

    # 4. Real Document Ingestion via API (Docreader + Chunking + Embeddings)
    synth_docs = ensure_synthetic_docs()
    uploaded = 0
    for fpath, kb_name in synth_docs:
        kb_id = existing_kbs.get(kb_name)
        if not kb_id:
            continue
        if args.dry_run:
            uploaded += 1
            continue
        # Check if already ingested by filename
        fname = os.path.basename(fpath)
        exists = run_psql(f"SELECT COUNT(*) FROM knowledges WHERE knowledge_base_id='{kb_id}' AND file_name='{fname}' AND deleted_at IS NULL;")
        if exists == "0":
            res = upload_file_api(kb_id, fpath, token)
            if res.get("success"):
                uploaded += 1
    print(f"[OK] Documents submitted to real ingestion pipeline: {uploaded}")

    # 5. Custom Agents
    agents = [
        ("AUREN Executive Director", "Synthesizes cross-departmental intelligence for executive leadership."),
        ("AUREN Cloud & Neural Systems Architect", "Designs scalable cloud, pgvector, and LLM inference topologies."),
        ("AUREN Deep Web Researcher", "Conducts multi-source technical and market research."),
        ("AUREN Financial Intelligence Analyst", "Analyzes quarterly performance, ARR, and risk models."),
        ("AUREN Security Analyst", "Monitors zero-trust compliance, audit logs, and threat vectors."),
        ("AUREN Knowledge Curator", "Maintains knowledge base taxonomy, chunk quality, and citations."),
        ("AUREN Compliance Auditor", "Verifies regulatory controls and access governance."),
        ("AUREN Engineering Assistant", "Assists with Go, Vue 3, and Postgres architecture."),
    ]
    agent_sql = []
    for name, desc in agents:
        aid = det_uuid("agent", name)
        agent_sql.append(
            f"INSERT INTO custom_agents (id, tenant_id, name, description, is_builtin, created_by, created_at, updated_at) "
            f"SELECT '{aid}', {TENANT_ID}, '{name}', '{desc} [SYNTHETIC DEMO]', false, '{OWNER_ID}', NOW() - INTERVAL '60 days', NOW() "
            f"WHERE NOT EXISTS (SELECT 1 FROM custom_agents WHERE id='{aid}');"
        )
    run_psql("\n".join(agent_sql), args.dry_run)
    print(f"[OK] Custom agents seeded/verified: {len(agents)}")

    # 6. Automations & Historical Runs
    autos = [
        ("Daily Market & Technology Intelligence Pulse", "0 8 * * *"),
        ("Weekly Zero-Trust Security Sentinel", "0 9 * * 1"),
        ("Daily Infrastructure Health Summary", "0 7 * * *"),
        ("Weekly Executive Intelligence Brief", "0 17 * * 5"),
        ("Monthly Financial Performance Review", "0 10 1 * *"),
        ("Daily Knowledge Base Ingestion Monitor", "0 6 * * *"),
    ]
    auto_sql = []
    for name, cron in autos:
        auid = det_uuid("auto", name)
        tcfg = json.dumps({"type": "cron", "cron": cron})
        auto_sql.append(
            f"INSERT INTO automations (id, tenant_id, owner_user_id, name, description, enabled, instruction, trigger_config, created_at, updated_at) "
            f"SELECT '{auid}', {TENANT_ID}, '{OWNER_ID}', '{name}', 'Scheduled enterprise automation [SYNTHETIC DEMO]', true, 'Generate enterprise intelligence summary for {name}.', '{tcfg}', NOW() - INTERVAL '60 days', NOW() "
            f"WHERE NOT EXISTS (SELECT 1 FROM automations WHERE id='{auid}');"
        )
        for day_offset in range(1, 10):
            rid = det_uuid("autorun", f"{name}.{day_offset}")
            status = "failed" if day_offset == 5 else "completed"
            auto_sql.append(
                f"INSERT INTO automation_runs (id, automation_id, tenant_id, scheduled_at, trigger_kind, status, owner, created_at, updated_at) "
                f"SELECT '{rid}', '{auid}', {TENANT_ID}, NOW() - INTERVAL '{day_offset} days', 'cron', '{status}', '{OWNER_ID}', NOW() - INTERVAL '{day_offset} days', NOW() - INTERVAL '{day_offset} days' "
                f"WHERE NOT EXISTS (SELECT 1 FROM automation_runs WHERE id='{rid}');"
            )
    run_psql("\n".join(auto_sql), args.dry_run)
    print(f"[OK] Automations & historical runs seeded/verified: {len(autos)}")

    # 7. Audit Logs (200 events over 90 days) & Notifications (50)
    actions = ["user.login", "kb.create", "document.upload", "agent.execute", "automation.run", "role.assign", "policy.update"]
    audit_sql = []
    existing_audit = int(run_psql(f"SELECT COUNT(*) FROM audit_logs WHERE details->>'synthetic_demo' = 'true';", args.dry_run) or "0") if not args.dry_run else 0
    if existing_audit == 0:
        for i in range(200):
            act = actions[i % len(actions)]
            days = i % 90
            audit_sql.append(
                f"INSERT INTO audit_logs (tenant_id, actor_user_id, actor_role, action, target_type, outcome, details, created_at) "
                f"VALUES ({TENANT_ID}, '{OWNER_ID}', 'owner', '{act}', 'enterprise_resource', 'success', '{{\"synthetic_demo\": true}}'::jsonb, NOW() - INTERVAL '{days} days');"
            )
    for i in range(50):
        nid = det_uuid("notif", str(i))
        read_at = "NOW()" if i % 3 != 0 else "NULL"
        audit_sql.append(
            f"INSERT INTO notifications (id, tenant_id, user_id, kind, title, body, read_at, created_at) "
            f"SELECT '{nid}', {TENANT_ID}, '{OWNER_ID}', 'enterprise_pulse', 'Enterprise Intelligence Update #{i+1}', 'Automated system notification [SYNTHETIC DEMO]', {read_at}, NOW() - INTERVAL '{i} days' "
            f"WHERE NOT EXISTS (SELECT 1 FROM notifications WHERE id='{nid}');"
        )
    run_psql("\n".join(audit_sql), args.dry_run)
    print("[OK] Audit logs (200) & notifications (50) seeded/verified.")
    print("=== Seeding Complete ===")


if __name__ == "__main__":
    main()
