import os
import sys
import re
import glob


REPLACEMENTS = [
    # URLs and Doc links
    ("https://github.com/Tencent/AUREN/blob/main/cli/README.md", "#"),
    ("https://github.com/Tencent/AUREN/issues/new", "#"),
    ("https://github.com/Tencent/AUREN", "#"),
    ("https://github.com/Tencent/BrowserSkill", "#"),
    ("https://github.com/Tencent", "#"),
    ("https://auren.weixin.qq.com/docs/", "#"),
    ("https://auren.weixin.qq.com", "#"),
    
    # Wiki / Hero replacements
    ("RAG Q&A, ReAct Agent and Wiki — an LLM-powered enterprise knowledge framework", 
     "Neural RAG & Autonomous ReAct Agents — Enterprise Intelligence Platform"),
    ("RAG retrieval, agentic reasoning and Wiki knowledge bases — so your documents are truly understood and put to work",
     "Neural RAG retrieval, agentic reasoning and local Crawl4AI — transforming enterprise intelligence"),
    ("LLM-Powered Enterprise Knowledge Framework",
     "AUREN Enterprise Intelligence Platform"),
    ("Wiki Knowledge Base", "Neural Knowledge Base"),
    ("wiki:\"Wiki Knowledge Base\"", "wiki:\"Neural Knowledge Base\""),
    ("wikiTitle:\"Wiki Knowledge Base\"", "wikiTitle:\"Neural Knowledge Base\""),
    ("Distills documents into structured, interlinked knowledge",
     "Transforms enterprise documents into structured neural representations and semantic vectors"),
    ("New to AUREN?", "New to AUREN?"),
    ("Create your account and start using AUREN", "Create your account and start using AUREN"),
    ("AUREN Assistant", "AUREN Assistant"),
    ("Meet the AUREN Assistant", "Meet the AUREN Assistant"),
    ("Welcome to AUREN", "Welcome to AUREN"),
    
    # Brand Name
    ("AUREN", "AUREN"),
    ("auren", "auren"),
    
    # Remaining Green hex colors to AUREN Blue
    ("#07C05F", "#0052D9"),
    ("#07c05f", "#0052D9"),
    ("#06b04d", "#003cab"),
    ("#2ba471", "#0052D9"),
    ("#00a870", "#0052D9"),
    ("#059669", "#0052D9"),
    ("#10b981", "#0052D9"),
    ("#34d399", "#266fe8"),
]

def patch_file(fpath):
    try:
        with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
    except Exception as e:
        print(f"Error reading {fpath}: {e}")
        return

    modified = content
    for old, new in REPLACEMENTS:
        if old in modified:
            modified = modified.replace(old, new)

    if modified != content:
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(modified)
        print(f"Patched: {os.path.basename(fpath)}")

def main():
    target_dir = sys.argv[1] if len(sys.argv) > 1 else "/tmp/nginx_html"
    assets_dir = os.path.join(target_dir, "assets") if os.path.exists(os.path.join(target_dir, "assets")) else target_dir
    if not os.path.exists(assets_dir):
        print(f"Assets dir not found: {assets_dir}")
        return

    files = glob.glob(os.path.join(assets_dir, "*"))
    print(f"Scanning {len(files)} files in {assets_dir}...")
    for fpath in files:
        if fpath.endswith((".js", ".css", ".html", ".svg", ".json")):
            patch_file(fpath)

    idx_path = os.path.join(target_dir, "index.html")
    if os.path.exists(idx_path):
        patch_file(idx_path)

if __name__ == "__main__":
    main()
