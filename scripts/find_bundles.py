import glob
import os

for f in glob.glob('/tmp/nginx_html/assets/*.js'):
    try:
        with open(f, 'r', encoding='utf-8') as fp:
            c = fp.read()
            if 'model-selector-dropdown' in c:
                print('model-selector-dropdown in:', os.path.basename(f))
            if 'dropdown-user-header' in c:
                print('dropdown-user-header in:', os.path.basename(f))
            if 'aurencloud' in c:
                print('aurencloud in:', os.path.basename(f))
            if 'aurencloud' in c:
                print('aurencloud in:', os.path.basename(f))
            if 'creatChat' in c:
                print('creatChat referenced in:', os.path.basename(f))
    except Exception as e:
        pass
