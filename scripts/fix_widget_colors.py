import os

for fname in ["auren-widget.js", "auren-widget.js"]:
    p = os.path.join("/tmp/nginx_html", fname)
    if os.path.exists(p):
        with open(p, "r", encoding="utf-8") as f:
            c = f.read()
        c = c.replace("#07C05F", "#0052D9").replace("#07c05f", "#0052D9")
        with open(p, "w", encoding="utf-8") as f:
            f.write(c)

print("Updated widgets with #0052D9")
