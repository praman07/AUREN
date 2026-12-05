import os
import re

def process_file(file_path):
    if not os.path.exists(file_path):
        return
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    original = content

    # Clean external doc & github links
    content = content.replace("https://github.com/Tencent/AUREN", "#")
    content = content.replace("https://auren.weixin.qq.com/docs/", "#")
    content = content.replace("https://auren.weixin.qq.com", "#")
    content = content.replace("https://github.com/Tencent/BrowserSkill", "#")
    content = content.replace("https://github.com/Tencent", "#")

    # Replace Wiki in general descriptions & titles
    content = content.replace("RAG Q&A, ReAct Agent and Wiki — an LLM-powered enterprise knowledge framework", 
                              "Neural RAG & Autonomous ReAct Agents — Enterprise Intelligence Platform")
    content = content.replace("RAG retrieval, agentic reasoning and Wiki knowledge bases — so your documents are truly understood and put to work",
                              "Neural RAG retrieval, agentic reasoning and local Crawl4AI — transforming enterprise intelligence")
    content = content.replace("LLM-Powered Enterprise Knowledge Framework",
                              "AUREN Enterprise Intelligence Platform")
    content = content.replace("Create your account and start using AUREN",
                              "Create your account and start using AUREN")
    content = content.replace("New to AUREN?", "New to AUREN?")
    content = content.replace("Wiki Knowledge Base", "Neural Knowledge Base")
    content = content.replace("Distills documents into structured, interlinked knowledge",
                              "Transforms documents into structured neural representations and semantic vectors")

    # Rebrand any remaining AUREN to AUREN
    content = content.replace("AUREN", "AUREN")
    content = content.replace("auren", "auren")

    if content != original:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Patched: {file_path}")

def main():
    # Process files in frontend/dist and container /usr/share/nginx/html
    dirs_to_check = [
        "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/dist",
        "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/src",
    ]
    for d in dirs_to_check:
        for root, _, files in os.walk(d):
            for file in files:
                if file.endswith((".js", ".css", ".html", ".vue", ".ts", ".json")):
                    process_file(os.path.join(root, file))

if __name__ == "__main__":
    main()
