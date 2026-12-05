import urllib.request
import json
import time

# 1. Login as admin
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

# 2. Create a session
session_req = urllib.request.Request(
    'http://localhost:8088/api/v1/sessions',
    data=json.dumps({
        'title': 'AUREN Neural RAG Test Session',
        'knowledge_bases': ['auren-kb-systems-01']
    }).encode('utf-8'),
    headers=headers,
    method='POST'
)
with urllib.request.urlopen(session_req) as resp:
    s_res = json.loads(resp.read().decode('utf-8'))
    session_id = s_res.get('data', {}).get('id')
    print(f"Created RAG Session ID: {session_id}")

# 3. Send a test query to KnowledgeQA
qa_req = urllib.request.Request(
    f'http://localhost:8088/api/v1/knowledge-chat/{session_id}',
    data=json.dumps({
        'query': 'What is the child chunk size and embedding model used in AUREN architecture?'
    }).encode('utf-8'),
    headers=headers,
    method='POST'
)

print("Dispatching RAG query to AUREN Neural Systems KB...")
t0 = time.time()
with urllib.request.urlopen(qa_req) as resp:
    content_chunks = []
    for line in resp:
        line_str = line.decode('utf-8', errors='ignore')
        if line_str.startswith('data:'):
            data_part = line_str[5:].strip()
            if data_part:
                try:
                    payload = json.loads(data_part)
                    delta = payload.get('delta', '') or payload.get('content', '') or payload.get('text', '')
                    if delta:
                        content_chunks.append(delta)
                except Exception:
                    pass
        elif line_str.strip() and not line_str.startswith('event:'):
            content_chunks.append(line_str.strip())
            
    elapsed = time.time() - t0
    full_output = "".join(content_chunks)
    print(f"\nRAG Response received in {elapsed:.2f}s:")
    print(full_output[:600] if full_output else "(Received stream ended)")
