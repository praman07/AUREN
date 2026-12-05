import urllib.request
import json

req = urllib.request.Request(
    'http://localhost:8088/api/v1/auth/login',
    data=json.dumps({'email': 'admin@auren.ai', 'password': 'AurenAdmin2026!'}).encode('utf-8'),
    headers={'Content-Type': 'application/json'}
)
with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode('utf-8'))
token = data['token']

req2 = urllib.request.Request(
    'http://localhost:8088/api/v1/agents',
    headers={'Authorization': f'Bearer {token}'}
)
with urllib.request.urlopen(req2) as resp:
    agents = json.loads(resp.read().decode('utf-8'))

print("=== AGENTS LIST ===")
agent_list = agents.get('data') if isinstance(agents.get('data'), list) else agents.get('data', {}).get('agents', [])
for a in agent_list:
    print(f"ID: {a['id']:<30} Name: {a['name']:<28} Builtin: {str(a.get('is_builtin')):<6} Model: {a.get('config', {}).get('model_id')}")

req3 = urllib.request.Request(
    'http://localhost:8088/api/v1/models',
    headers={'Authorization': f'Bearer {token}'}
)
with urllib.request.urlopen(req3) as resp:
    models = json.loads(resp.read().decode('utf-8'))

print("\n=== MODELS LIST ===")
model_list = models.get('data') if isinstance(models.get('data'), list) else models.get('data', {}).get('models', [])
for m in model_list:
    print(f"ID: {m['id']:<28} Name: {m['name']:<35} Type: {m.get('type')}")

