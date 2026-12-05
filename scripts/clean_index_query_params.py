import os
import re

INDEX_PATH = "/tmp/nginx_html/index.html"

with open(INDEX_PATH, "r", encoding="utf-8") as f:
    c = f.read()

# Remove ?v=... from module scripts and link tags
c = re.sub(r'(\.js|\.css)\?v=[^\s"\'><]+', r'\1', c)

with open(INDEX_PATH, "w", encoding="utf-8") as f:
    f.write(c)

print("Cleaned index.html successfully")
