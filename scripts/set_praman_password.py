import subprocess

# Admin hash that works with AurenAdmin2026!
# $2b$12$J5fRjjfH0xXpGX4CNStv5u5d8AJqRprJJeCzjVoCdfV2FhVb9KLOi

sql = """
UPDATE users 
SET password_hash = '$2b$12$J5fRjjfH0xXpGX4CNStv5u5d8AJqRprJJeCzjVoCdfV2FhVb9KLOi'
WHERE username = 'praman';
"""

p = subprocess.Popen(
    ["docker", "exec", "-i", "AUREN-postgres", "psql", "-U", "postgres", "-d", "AUREN"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)
out, err = p.communicate(input=sql)
print("STDOUT:", out)
print("STDERR:", err)
