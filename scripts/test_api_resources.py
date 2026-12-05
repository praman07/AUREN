import urllib.request
import json

req = urllib.request.Request(
    'http://localhost:8088/api/v1/auth/login', 
    data=json.dumps({'email': 'admin@auren.ai', 'password': 'AurenAdmin2026!'}).encode('utf-8'),
    headers={'Content-Type': 'application/json'},
    method='POST'
)
with urllib.request.urlopen(req) as resp:
    res = json.loads(resp.read().decode('utf-8'))
    token = res.get('token')

headers = {
    'Authorization': f'Bearer {token}',
    'X-Tenant-ID': '10000',
    'Content-Type': 'application/json'
}

def get(path):
    r = urllib.request.Request(f'http://localhost:8088/api/v1{path}', headers=headers, method='GET')
    with urllib.request.urlopen(r) as resp:
        return json.loads(resp.read().decode('utf-8'))

# Test Knowledge Bases
kb_res = get('/knowledge-bases')
kbs = kb_res.get('data', [])
print(f"Knowledge Bases Found ({len(kbs)}):")
for kb in kbs:
    print(f" - [{kb.get('id')}] {kb.get('name')}")

# Test Agents
agent_res = get('/agents')
agents = agent_res.get('data', [])
print(f"\nAgents List ({len(agents)}):")
for ag in agents:
    print(f" - [{ag.get('id')}] {ag.get('name')} (Builtin: {ag.get('is_builtin')})")

# Test Models
models_res = get('/models')
models = models_res.get('data', [])
print(f"\nModels Registered ({len(models)}):")
for m in models:
    print(f" - [{m.get('id')}] {m.get('name')} (Default: {m.get('is_default')})")
