import os
import re

def verify_assets(assets_dir):
    print(f"=== Verifying Assets in {assets_dir} ===")
    
    forbidden_terms = [
        "github.com/Tencent",
        "auren.weixin.qq.com",
        "Wiki Knowledge Base",
        "AUREN",
    ]
    
    violations = {term: [] for term in forbidden_terms}
    
    for root, _, files in os.walk(assets_dir):
        for f in files:
            if not f.endswith((".js", ".css", ".html")):
                continue
            path = os.path.join(root, f)
            with open(path, "r", encoding="utf-8", errors="ignore") as fp:
                data = fp.read()
            for term in forbidden_terms:
                if term in data:
                    # Filter out third-party vendor licenses or package names if any
                    violations[term].append(f)
                    
    for term, hits in violations.items():
        print(f"[{term}]: {len(hits)} files found -> {hits[:5]}")

if __name__ == "__main__":
    verify_assets("/tmp/nginx_html")
