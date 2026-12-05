import os
import glob
import re

ASSETS_DIR = "/tmp/nginx_html/assets"

def main():
    files = glob.glob(os.path.join(ASSETS_DIR, "*"))
    print(f"Scanning {len(files)} files in {ASSETS_DIR}...")
    
    # Also copy auren.png to auren-BoLwP3xK.png and auren-BoLwP3xK.png
    src_logo = "/tmp/auren_assets/auren.png"
    if os.path.exists(src_logo):
        for dst_name in ["auren-BoLwP3xK.png", "logo-CgXhuibh.png", "auren-BoLwP3xK.png", "auren.png"]:
            dst = os.path.join(ASSETS_DIR, dst_name)
            with open(src_logo, "rb") as sf, open(dst, "wb") as df:
                df.write(sf.read())
            print(f"Wrote AUREN logo to: {dst_name}")

    src_ico = "/tmp/auren_assets/favicon.ico"
    if os.path.exists(src_ico):
        for dst_name in ["favicon.ico", "favicon-bEsoBimf.ico"]:
            dst = os.path.join("/tmp/nginx_html", dst_name) if dst_name == "favicon.ico" else os.path.join(ASSETS_DIR, dst_name)
            with open(src_ico, "rb") as sf, open(dst, "wb") as df:
                df.write(sf.read())
            print(f"Wrote AUREN favicon to: {dst_name}")

    patched_count = 0
    for f in files:
        if not f.endswith((".js", ".css", ".html", ".svg", ".json")):
            continue
        try:
            with open(f, "r", encoding="utf-8", errors="ignore") as fp:
                c = fp.read()
        except Exception:
            continue

        mod = c
        # Replace AUREN with AUREN
        if "AUREN" in mod:
            mod = mod.replace("AUREN", "AUREN")
        if "auren" in mod:
            # Replace occurrences of auren in user-facing / visual contexts
            mod = mod.replace("auren-BoLwP3xK.png", "auren-BoLwP3xK.png")
            mod = mod.replace("auren.png", "auren.png")
            mod = mod.replace("auren", "auren")

        if mod != c:
            with open(f, "w", encoding="utf-8") as fp:
                fp.write(mod)
            patched_count += 1
            print(f"Patched: {os.path.basename(f)}")

    # Check index.html
    idx = "/tmp/nginx_html/index.html"
    if os.path.exists(idx):
        with open(idx, "r", encoding="utf-8") as fp:
            c = fp.read()
        mod = c.replace("AUREN", "AUREN").replace("auren", "auren")
        mod = mod.replace("auren-BoLwP3xK.png", "auren-BoLwP3xK.png")
        if mod != c:
            with open(idx, "w", encoding="utf-8") as fp:
                fp.write(mod)
            print("Patched index.html")

    print(f"Done! Patched {patched_count} files in {ASSETS_DIR}.")

if __name__ == "__main__":
    main()
