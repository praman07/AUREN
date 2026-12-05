import os

greens = ["#07c05f", "#07C05F", "#06b04d", "#06B04D", "#2ba471", "#00a870", "#059669"]
found = {}
for root, _, files in os.walk("/tmp/nginx_html"):
    for f in files:
        if not f.endswith((".css", ".js", ".svg", ".html")):
            continue
        p = os.path.join(root, f)
        with open(p, "r", encoding="utf-8", errors="ignore") as fp:
            data = fp.read()
        for g in greens:
            if g in data:
                found.setdefault(g, []).append(f)

for g, files in found.items():
    print(f"Green color [{g}]: found in {len(files)} files -> {files[:3]}")
if not found:
    print("Zero green color hex codes found in any asset!")
