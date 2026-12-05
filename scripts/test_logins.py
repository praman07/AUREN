import urllib.request
import json

users = [
    ('admin@auren.ai', 'AurenAdmin2026!'),
    ('architect@auren.ai', 'AurenArchitect2026!'),
    ('analyst@auren.ai', 'AurenAnalyst2026!'),
    ('auditor@auren.ai', 'AurenAuditor2026!')
]

for email, password in users:
    req = urllib.request.Request(
        'http://localhost:8088/api/v1/auth/login', 
        data=json.dumps({'email': email, 'password': password}).encode('utf-8'),
        headers={'Content-Type': 'application/json'},
        method='POST'
    )
    try:
        with urllib.request.urlopen(req) as resp:
            res = json.loads(resp.read().decode('utf-8'))
            role = res.get('memberships', [{}])[0].get('role')
            workspace = res.get('memberships', [{}])[0].get('tenant_name')
            print(f"User {email:22} | Role: {role:12} | Workspace: {workspace} -> OK!")
    except Exception as e:
        print(f"User {email} FAILED: {e}")
