import subprocess
import os

res = subprocess.run(['docker', 'exec', 'AUREN-frontend', 'find', '/usr/share/nginx/html/assets', '-type', 'f'], capture_output=True, text=True)
files = [f.strip() for f in res.stdout.splitlines() if f.strip()]
print(f"Found {len(files)} assets in frontend container.")

replacements = [
    (b'#07C05F', b'#0052D9'),
    (b'#07c05f', b'#0052D9'),
    (b'#06b04d', b'#0052D9'),
    (b'#06B04D', b'#0052D9'),
    (b'#05963f', b'#003cab'),
    (b'#05963F', b'#003cab'),
    (b'#10d56b', b'#2b75ff'),
    (b'#10D56B', b'#2b75ff'),
    (b'#e8f8f0', b'#e8f2ff'),
    (b'#eaf8f1', b'#e8f2ff'),
    (b'#f0fbf5', b'#f4f8ff'),
    (b'#2ba471', b'#0052D9'),
    (b'#2BA471', b'#0052D9'),
]

updated_count = 0
for file_path in files:
    cat_res = subprocess.run(['docker', 'exec', 'AUREN-frontend', 'cat', file_path], capture_output=True)
    if cat_res.returncode != 0:
        continue
    content = cat_res.stdout
    modified = False
    for old, new in replacements:
        if old in content:
            content = content.replace(old, new)
            modified = True
            
    if modified:
        p = subprocess.Popen(['docker', 'exec', '-i', 'AUREN-frontend', 'sh', '-c', f'cat > "{file_path}"'], stdin=subprocess.PIPE)
        p.communicate(input=content)
        updated_count += 1
        print(f"Updated: {os.path.basename(file_path)}")

print(f"COMPLETE: Updated {updated_count} files.")
