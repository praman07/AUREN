import os
import shutil

SRC_LOGO = "/tmp/auren_assets/auren.png"
SRC_ICO = "/tmp/auren_assets/favicon.ico"
SRC_PNG_ICO = "/tmp/auren_assets/favicon.png"

TARGETS_LOGO = [
    "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/src/assets/img/auren.png",
    "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/src/assets/img/auren.png",
    "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/dist/assets/auren-BoLwP3xK.png",
    "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/dist/assets/logo-CgXhuibh.png",
    "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/dist/assets/auren-BoLwP3xK.png",
    "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/dist/assets/auren.png",
    "/tmp/nginx_html/assets/auren-BoLwP3xK.png",
    "/tmp/nginx_html/assets/logo-CgXhuibh.png",
    "/tmp/nginx_html/assets/auren-BoLwP3xK.png",
    "/tmp/nginx_html/assets/auren.png",
    "/mnt/c/Users/HomePC/Auren V2/AUREN/website-docs/homepage/public/docs/_home/brand/auren-original.png",
]

TARGETS_ICO = [
    "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/public/favicon.ico",
    "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/dist/favicon.ico",
    "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/dist/assets/favicon-bEsoBimf.ico",
    "/tmp/nginx_html/favicon.ico",
    "/tmp/nginx_html/assets/favicon-bEsoBimf.ico",
]

def main():
    for target in TARGETS_LOGO:
        d = os.path.dirname(target)
        if os.path.exists(d):
            shutil.copyfile(SRC_LOGO, target)
            print(f"Deployed logo to: {target}")

    for target in TARGETS_ICO:
        d = os.path.dirname(target)
        if os.path.exists(d):
            shutil.copyfile(SRC_ICO, target)
            print(f"Deployed favicon to: {target}")

if __name__ == "__main__":
    main()
