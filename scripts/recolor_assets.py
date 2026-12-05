import subprocess

def run():
    res = subprocess.run(['docker', 'exec', 'AUREN-frontend', 'sh', '-c', 'ls /usr/share/nginx/html/assets/'], capture_output=True, text=True)
    files = res.stdout.strip().split()
    for f in files:
        if f.endswith(('.css', '.js', '.svg', '.html')):
            subprocess.run([
                'docker', 'exec', 'AUREN-frontend', 'sed', '-i',
                '-e', 's/#07C05F/#0052D9/gI',
                '-e', 's/#07c05f/#0052D9/gI',
                '-e', 's/#06b04d/#0052D9/gI',
                '-e', 's/#05963f/#003cab/gI',
                '-e', 's/#10d56b/#2b75ff/gI',
                '-e', 's/#e8f8f0/#e8f2ff/gI',
                '-e', 's/#eaf8f1/#e8f2ff/gI',
                '-e', 's/#f0fbf5/#f4f8ff/gI',
                f'/usr/share/nginx/html/assets/{f}'
            ])
    print('All assets recolored to blue #0052D9!')

if __name__ == '__main__':
    run()
