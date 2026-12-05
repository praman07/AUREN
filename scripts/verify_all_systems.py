import os
import sys
import subprocess
import requests
import json

BASE_URL = "http://localhost:8088"

def test_logins():
    print("--- 1. Testing RBAC Logins ---")
    users = [
        ("admin@auren.ai", "AurenAdmin2026!"),
        ("architect@auren.ai", "AurenArchitect2026!"),
        ("analyst@auren.ai", "AurenAnalyst2026!"),
        ("auditor@auren.ai", "AurenAuditor2026!"),
        ("pramanbhogal13@gmail.com", "AurenAdmin2026!"),
    ]
    tokens = {}
    for email, pwd in users:
        try:
            resp = requests.post(f"{BASE_URL}/api/v1/auth/login", json={"email": email, "password": pwd}, timeout=10)
            data = resp.json()
            if resp.status_code == 200 and data.get("success") is True:
                t = data.get("token") or data.get("access_token")
                role = (data.get("memberships") or [{}])[0].get("role", "owner/admin")
                print(f"  [PASS] User '{email}' authenticated successfully (Role: {role}).")
                tokens[email] = t
            else:
                print(f"  [FAIL] User '{email}': {resp.status_code} {data}")
        except Exception as e:
            print(f"  [ERROR] User '{email}': {e}")
    return tokens

def test_models(token):
    print("\n--- 2. Testing NVIDIA Nemotron Model & Providers ---")
    headers = {"Authorization": f"Bearer {token}"}
    try:
        resp = requests.get(f"{BASE_URL}/api/v1/models", headers=headers, timeout=10)
        data = resp.json()
        models = data.get("data", [])
        print(f"  Total models available: {len(models)}")
        nvidia_models = [m for m in models if "nvidia" in m.get("name", "").lower() or "nemotron" in m.get("name", "").lower()]
        print(f"  NVIDIA Nemotron models: {[m.get('name') for m in nvidia_models]}")
    except Exception as e:
        print(f"  [ERROR] Fetching models: {e}")

def test_kbs(token):
    print("\n--- 3. Testing Seeded Knowledge Bases & Multi-Format Documents ---")
    headers = {"Authorization": f"Bearer {token}"}
    try:
        resp = requests.get(f"{BASE_URL}/api/v1/knowledge-bases", headers=headers, timeout=10)
        data = resp.json()
        kbs = data.get("data", [])
        print(f"  Total KBs seeded: {len(kbs)}")
        for kb in kbs:
            print(f"   * KB: '{kb.get('name')}' (ID: {kb.get('id')})")
    except Exception as e:
        print(f"  [ERROR] Fetching KBs: {e}")

def test_agents_and_automations(token):
    print("\n--- 4. Testing Seeded Agents and Automations ---")
    headers = {"Authorization": f"Bearer {token}"}
    try:
        resp = requests.get(f"{BASE_URL}/api/v1/agents", headers=headers, timeout=10)
        data = resp.json()
        agents = data.get("data", [])
        print(f"  Total custom agents seeded: {len(agents)}")
        for a in agents:
            print(f"   * Agent: '{a.get('name')}'")
    except Exception as e:
        print(f"  [ERROR] Fetching agents: {e}")

    try:
        resp = requests.get(f"{BASE_URL}/api/v1/automations", headers=headers, timeout=10)
        data = resp.json()
        autos = data.get("data", [])
        print(f"  Total automations seeded: {len(autos)}")
        for auto in autos:
            print(f"   * Automation: '{auto.get('name')}' (Cron: {auto.get('cron_expression')})")
    except Exception as e:
        print(f"  [ERROR] Fetching automations: {e}")

def test_crawl4ai_local():
    print("\n--- 5. Testing Local Crawl4AI Headless Extraction ---")
    try:
        res = subprocess.run(["crawl4ai", "https://example.com"], capture_output=True, text=True, timeout=30)
        if res.returncode == 0:
            print("  [PASS] Crawl4AI local CLI extracted URL cleanly.")
            data = json.loads(res.stdout)
            print(f"  Title: {data.get('title')}")
            snippet = (data.get('markdown') or '')[:120].replace('\n', ' ')
            print(f"  Extracted Markdown Snippet: {snippet}...")
        else:
            print(f"  [FAIL] Crawl4AI exit {res.returncode}: {res.stderr}")
    except Exception as e:
        print(f"  [ERROR] Crawl4AI execution: {e}")

if __name__ == "__main__":
    tokens = test_logins()
    admin_token = tokens.get("admin@auren.ai")
    if admin_token:
        test_models(admin_token)
        test_kbs(admin_token)
        test_agents_and_automations(admin_token)
    test_crawl4ai_local()
