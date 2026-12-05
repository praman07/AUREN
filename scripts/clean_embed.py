import os

paths = ["/tmp/nginx_html/embed.html", "/tmp/nginx_html/auren-widget.js"]
for p in paths:
    if os.path.exists(p):
        with open(p, "r", encoding="utf-8", errors="ignore") as f:
            c = f.read()
        c = c.replace("AUREN", "AUREN").replace("auren", "auren")
        with open(p, "w", encoding="utf-8") as f:
            f.write(c)
        print(f"Cleaned {p}")

# Also rename auren-widget.js or create auren-widget.js
if os.path.exists("/tmp/nginx_html/auren-widget.js"):
    with open("/tmp/nginx_html/auren-widget.js", "r", encoding="utf-8") as f:
        c = f.read()
    with open("/tmp/nginx_html/auren-widget.js", "w", encoding="utf-8") as f:
        f.write(c)
    print("Created auren-widget.js")
