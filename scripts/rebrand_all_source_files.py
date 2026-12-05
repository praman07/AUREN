import os
import re

ROOT_DIR = "/mnt/c/Users/HomePC/Auren V2/AUREN"

# Text replacements for source and compiled assets
REPLACEMENTS = [
    ("auren.png", "auren.png"),
    ("AUREN_BRAND_COLOR = '#07C05F'", "AUREN_BRAND_COLOR = '#0052D9'"),
    ("AUREN_BRAND_COLOR", "AUREN_BRAND_COLOR"),
    ("#07C05F", "#0052D9"),
    ("#07c05f", "#0052D9"),
    ("#06b04d", "#003CAB"),
    ("#2ba471", "#0052D9"),
    ("#00a870", "#0052D9"),
    ("#059669", "#0052D9"),
    ("AUREN Assistant", "AUREN Assistant"),
    ("AUREN Cloud", "AUREN Cloud"),
    ("AURENCloud", "AurenCloud"),
    ("AUREN CLI", "AUREN CLI"),
    ("AUREN", "AUREN"),
]

def process_file(fpath):
    try:
        with open(fpath, "r", encoding="utf-8", errors="ignore") as fp:
            content = fp.read()
    except Exception as e:
        return

    modified = content
    for old, new in REPLACEMENTS:
        if old in modified:
            modified = modified.replace(old, new)

    if modified != content:
        try:
            with open(fpath, "w", encoding="utf-8") as fp:
                fp.write(modified)
            print(f"Patched: {os.path.relpath(fpath, ROOT_DIR)}")
        except Exception as e:
            print(f"Error writing {fpath}: {e}")

def main():
    target_dirs = [
        os.path.join(ROOT_DIR, "frontend/src"),
        os.path.join(ROOT_DIR, "frontend/dist"),
        "/tmp/nginx_html",
    ]
    for d in target_dirs:
        if not os.path.exists(d):
            continue
        for root, _, files in os.walk(d):
            for f in files:
                if f.endswith((".vue", ".ts", ".js", ".css", ".html", ".json", ".svg", ".yaml", ".yml")):
                    process_file(os.path.join(root, f))

if __name__ == "__main__":
    main()
