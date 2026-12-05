import json
import time
import subprocess
import urllib.request
import urllib.error

BASE = "http://localhost:80"

def req(path, method="GET", data=None, token=None, tenant="10000"):
    headers = {"Content-Type": "application/json", "X-Tenant-ID": tenant}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    body = json.dumps(data).encode("utf-8") if data is not None else None
    r = urllib.request.Request(BASE + path, data=body, headers=headers, method=method)
    t0 = time.time()
    try:
        with urllib.request.urlopen(r, timeout=60) as resp:
            raw = resp.read().decode("utf-8", errors="ignore")
            return resp.status, time.time() - t0, raw
    except urllib.error.HTTPError as e:
        return e.code, time.time() - t0, e.read().decode("utf-8", errors="ignore")

results = {}

# T1: Unauthenticated check
st, dt, raw = req("/api/v1/knowledge-bases")
results["T1_unauth"] = (st, round(dt * 1000, 1), raw[:120])

# T2: RBAC Logins
users = [
    ("pramanbhogal13@gmail.com", "AurenAdmin2026!", "owner"),
    ("admin@auren.ai", "AurenAdmin2026!", "admin"),
    ("architect@auren.ai", "AurenArchitect2026!", "contributor"),
    ("analyst@auren.ai", "AurenAnalyst2026!", "contributor"),
    ("auditor@auren.ai", "AurenAuditor2026!", "viewer"),
]
tokens = {}
for email, pwd, expected in users:
    st, dt, raw = req("/api/v1/auth/login", "POST", {"email": email, "password": pwd})
    d = json.loads(raw)
    tok = d.get("token") or d.get("access_token")
    tokens[email] = tok
    results[f"login_{expected}_{email}"] = (st, round(dt * 1000, 1), d.get("success"))

admin_tok = tokens["admin@auren.ai"]
viewer_tok = tokens["auditor@auren.ai"]

# T3: Viewer RBAC write check (viewer trying to create KB -> expect 403)
st, dt, raw = req("/api/v1/knowledge-bases", "POST", {"name": "Blocked Test KB"}, token=viewer_tok)
results["T3_viewer_write_blocked"] = (st, round(dt * 1000, 1), raw[:120])

# T4: List Models, KBs, Agents, Automations, MCP, Orgs
for ep in ["/api/v1/models", "/api/v1/knowledge-bases", "/api/v1/agents", "/api/v1/automations", "/api/v1/mcp-services", "/api/v1/organizations"]:
    st, dt, raw = req(ep, token=admin_tok)
    d = json.loads(raw)
    data = d.get("data", [])
    if isinstance(data, dict) and "organizations" in data:
        cnt = len(data["organizations"])
    elif isinstance(data, list):
        cnt = len(data)
    else:
        cnt = 0
    results[f"list_{ep.split('/')[-1]}"] = (st, round(dt * 1000, 1), cnt)

# T5: Hybrid Search against auren-kb-systems-01
st, dt, raw = req("/api/v1/knowledge-bases/auren-kb-systems-01/hybrid-search", "POST", {
    "query_text": "NVIDIA Nemotron architecture embedding hybrid search"
}, token=admin_tok)
try:
    hs = json.loads(raw)
    hs_cnt = len(hs.get("data", []))
except Exception:
    hs_cnt = raw[:120]
results["T5_hybrid_search"] = (st, round(dt * 1000, 1), hs_cnt)

# T6: Create session & run live KnowledgeQA with NVIDIA Nemotron
st, dt, raw = req("/api/v1/sessions", "POST", {
    "title": "AUREN Audit Verification Session",
    "knowledge_base_id": "auren-kb-systems-01"
}, token=admin_tok)
sess_id = json.loads(raw).get("data", {}).get("id")
results["T6_create_session"] = (st, round(dt * 1000, 1), sess_id)

if sess_id:
    headers = {"Content-Type": "application/json", "X-Tenant-ID": "10000", "Authorization": f"Bearer {admin_tok}"}
    r = urllib.request.Request(
        f"{BASE}/api/v1/knowledge-chat/{sess_id}",
        data=json.dumps({"query": "Summarize the AUREN Neural System Architecture Blueprint in two concise sentences."}).encode("utf-8"),
        headers=headers,
        method="POST"
    )
    t0 = time.time()
    chunks = []
    with urllib.request.urlopen(r, timeout=60) as resp:
        for line in resp:
            s = line.decode("utf-8", errors="ignore").strip()
            if s.startswith("data:"):
                try:
                    p = json.loads(s[5:].strip())
                    txt = p.get("content") or p.get("delta") or p.get("text") or ""
                    if txt:
                        chunks.append(txt)
                except Exception:
                    pass
    results["T6_nemotron_rag_chat"] = (200, round(time.time() - t0, 2), "".join(chunks)[:260])

# T7: Crawl4AI local execution
t0 = time.time()
c_res = subprocess.run(["crawl4ai", "https://example.com", "--json"], capture_output=True, text=True, timeout=45)
dt = time.time() - t0
results["T7_crawl4ai_local"] = (c_res.returncode, round(dt, 2), len(c_res.stdout), c_res.stdout[:180])

print(json.dumps(results, indent=2))

