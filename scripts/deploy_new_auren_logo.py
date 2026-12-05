import os
import shutil

WHITE_LOGO = "/tmp/auren_processed/auren_logo_white.png"
FAV_ICO = "/tmp/auren_processed/favicon.ico"
FAV_PNG = "/tmp/auren_processed/favicon.png"

TARGETS_LOGO = [
    "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/src/assets/img/auren.png",
    "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/src/assets/img/auren.png",
    "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/dist/assets/auren-BoLwP3xK.png",
    "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/dist/assets/auren-BoLwP3xK.png",
    "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/dist/assets/logo-CgXhuibh.png",
    "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/dist/assets/auren.png",
    "/tmp/nginx_html/assets/auren-BoLwP3xK.png",
    "/tmp/nginx_html/assets/auren-BoLwP3xK.png",
    "/tmp/nginx_html/assets/logo-CgXhuibh.png",
    "/tmp/nginx_html/assets/auren.png",
]

TARGETS_ICO = [
    "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/public/favicon.ico",
    "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/dist/favicon.ico",
    "/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/dist/assets/favicon-bEsoBimf.ico",
    "/tmp/nginx_html/favicon.ico",
    "/tmp/nginx_html/assets/favicon-bEsoBimf.ico",
]

def main():
    for t in TARGETS_LOGO:
        d = os.path.dirname(t)
        if os.path.exists(d):
            shutil.copyfile(WHITE_LOGO, t)
            print(f"Updated logo: {t}")

    for t in TARGETS_ICO:
        d = os.path.dirname(t)
        if os.path.exists(d):
            shutil.copyfile(FAV_ICO, t)
            print(f"Updated favicon: {t}")

if __name__ == "__main__":
    main()
