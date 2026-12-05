import os
import re

FRONTEND_SRC = "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/src"

def scan():
    results = {}
    for root, _, files in os.walk(FRONTEND_SRC):
        for f in files:
            if not f.endswith((".ts", ".vue", ".js", ".json", ".html")):
                continue
            p = os.path.join(root, f)
            with open(p, "r", encoding="utf-8", errors="ignore") as fp:
                lines = fp.readlines()
            for idx, line in enumerate(lines, 1):
                if re.search(r'auren', line, re.IGNORECASE):
                    results.setdefault(os.path.relpath(p, FRONTEND_SRC), []).append((idx, line.strip()))
    
    print(f"Total files with 'auren': {len(results)}")
    for rel_path, hits in list(results.items())[:15]:
        print(f"\nFile: {rel_path} ({len(hits)} occurrences)")
        for line_no, text in hits[:3]:
            print(f"  Line {line_no}: {text[:100]}")

if __name__ == "__main__":
    scan()
