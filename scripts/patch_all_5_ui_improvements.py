import os
import sys
import re

ASSETS_DIR = "/tmp/nginx_html/assets"

def patch_file(filename, replacements):
    fpath = os.path.join(ASSETS_DIR, filename)
    if not os.path.exists(fpath):
        print(f"[ERROR] File not found: {fpath}")
        return False
    with open(fpath, "r", encoding="utf-8") as f:
        content = f.read()
    
    modified = content
    for idx, (target, replacement, desc) in enumerate(replacements):
        if target in modified:
            modified = modified.replace(target, replacement)
            print(f"[OK] {filename}: Applied '{desc}'")
        else:
            print(f"[WARN] {filename}: Target NOT found for '{desc}'")
    
    if modified != content:
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(modified)
        print(f"[SUCCESS] Wrote modified {filename}")
        return True
    else:
        print(f"[NOOP] No changes for {filename}")
        return False

def main():
    print("=== Patching All 5 UI Improvements ===")

    # 1. hostWorkspace-BkWD9aVE.js
    hw_replacements = [
        # 1A: Remove "+ Add Model" button from header
        (
            's("button",{class:"model-selector-add",type:"button",onClick:t[10]||(t[10]=v=>Pn("__add_model__"))},[t[26]||(t[26]=s("span",{class:"add-icon"},"+",-1)),s("span",K1,h(e.$t("input.addModel")),1)])',
            'L("",!0)',
            "1A: Remove '+ Add Model' button from model dropdown header"
        ),
        # 1B: Filter availableModels so ONLY active model is shown in the dropdown list
        (
            'Ee(b(q),v=>(l(),c("div",{key:v.id,class:Q(["model-option",{selected:!Xt.value&&v.id===hn.value}]),onClick:I=>Pn(v.id||"")}',
            'Ee(b(q).filter(v=>v.id===hn.value||!hn.value),v=>(l(),c("div",{key:v.id,class:Q(["model-option",{selected:!Xt.value&&v.id===hn.value}]),onClick:I=>Pn(v.id||"")}',
            "1B: Filter available models to show only the active model"
        )
    ]
    patch_file("hostWorkspace-BkWD9aVE.js", hw_replacements)

    # 2. index-D5F7df1x.css
    css_replacements = [
        # 2A: Sidebar logo in light mode - pure crisp black
        (
            '.aside_box .logo_box .logo[data-v-1cc80d82]{width:108px;height:auto}',
            '.aside_box .logo_box .logo[data-v-1cc80d82]{width:108px;height:auto;filter:brightness(0);transition:filter .2s ease}',
            "2A: Sidebar logo black silhouette in light mode"
        ),
        # 2B: Sidebar logo in dark mode - pure white (no inversion)
        (
            'html[theme-mode=dark] .aside_box .logo_box .logo{filter:invert(1) hue-rotate(180deg)}',
            'html[theme-mode=dark] .aside_box .logo_box .logo,[theme-mode=dark] .aside_box .logo_box .logo,.dark .aside_box .logo_box .logo{filter:none!important}',
            "2B: Sidebar logo pure white in dark mode"
        )
    ]
    patch_file("index-D5F7df1x.css", css_replacements)

    # 3. tdesign-icon-offline-CpMGyX0Y.js
    i18n_replacements = [
        # 4A: normalizeMainLocale -> always return "en-US"
        (
            'function ms(t){const e=t?.trim()??"";if(TA.includes(e))return e;const r=e.toLowerCase();return r==="zh-tw"||r==="zh-hk"||r==="zh-mo"||r.startsWith("zh-hant")?"zh-TW":r.startsWith("zh")?"zh-CN":r.startsWith("en")?"en-US":r.startsWith("ru")?"ru-RU":r.startsWith("ko")?"ko-KR":r.startsWith("ja")?"ja-JP":Tu}',
            'function ms(t){return"en-US"}',
            "4A: Lock normalizeMainLocale strictly to en-US"
        ),
        # 4B: resolveInitialLocale -> always return "en-US"
        (
            'function VK(){const t=typeof window<"u"?window.__RUNTIME_CONFIG__?.DEFAULT_LOCALE:void 0,e=NK,r=$K()||MK(t,e?.VITE_DEFAULT_LOCALE);return ms(r)}',
            'function VK(){return"en-US"}',
            "4B: Lock resolveInitialLocale strictly to en-US"
        )
    ]
    patch_file("tdesign-icon-offline-CpMGyX0Y.js", i18n_replacements)

    # 4. index-DwdOkR_1.js (UserMenu & Settings)
    dwd_file = os.path.join(ASSETS_DIR, "index-DwdOkR_1.js")
    if os.path.exists(dwd_file):
        with open(dwd_file, "r", encoding="utf-8") as f:
            dwd_content = f.read()

        dwd_mod = dwd_content

        # 3A: Remove guide button in profile header
        target_guide = 'n(Pe,{content:Re.$t("newUserGuide.reopen"),placement:"top"},{default:r(()=>[e("button",{type:"button",class:"dropdown-guide-btn","aria-label":Re.$t("newUserGuide.reopen"),onClick:kt(De,["stop"])},[n(H,{name:"help-circle",size:"14px"})],8,np)]),_:1},8,["content"])'
        if target_guide in dwd_mod:
            dwd_mod = dwd_mod.replace(target_guide, 'm("",!0)')
            print("[OK] index-DwdOkR_1.js: Removed guide reopen button from user header")
        else:
            print("[WARN] index-DwdOkR_1.js: target_guide not found")

        # 3B: Remove Help & Docs and GitHub items from UserMenu
        # Look for: qe[18]||(qe[18]=e("div",{class:"menu-divider"},null,-1)),e("div",{class:"menu-item",onClick:fe}...
        help_pattern = re.compile(r'qe\[18\]\|\|\(qe\[18\]=e\("div",\{class:"menu-divider"\},null,-1\)\),e\("div",\{class:"menu-item",onClick:fe\},\[n\(H,\{name:"help-circle".*?8,cp\),', re.DOTALL)
        match_help = help_pattern.search(dwd_mod)
        if match_help:
            dwd_mod = dwd_mod[:match_help.start()] + dwd_mod[match_help.end():]
            print("[OK] index-DwdOkR_1.js: Removed Help & Docs and GitHub menu items")
        else:
            print("[WARN] index-DwdOkR_1.js: Help & Docs pattern not found, trying literal match")

        # 4C: Remove language picker from GeneralSettings
        start_idx = dwd_mod.find('e("div",fb,[e("div",hb,[e("label",null,t(R.$t("language.language")),1)')
        if start_idx != -1:
            end_marker = '["modelValue","placeholder"])])]),'
            end_idx = dwd_mod.find(end_marker, start_idx)
            if end_idx != -1:
                end_pos = end_idx + len(end_marker)
                dwd_mod = dwd_mod[:start_idx] + dwd_mod[end_pos:]
                print("[OK] index-DwdOkR_1.js: Removed language selection row from GeneralSettings")
            else:
                print("[WARN] index-DwdOkR_1.js: Language row end marker not found")
        else:
            print("[WARN] index-DwdOkR_1.js: Language row start not found")

        # 5A: Remove AUREN Cloud / Auren Cloud nav item
        target_cloud_nav = '{key:"aurencloud",icon:"",label:"AUREN Cloud"},'
        if target_cloud_nav in dwd_mod:
            dwd_mod = dwd_mod.replace(target_cloud_nav, '')
            print("[OK] index-DwdOkR_1.js: Removed aurencloud nav item")

        # 5B: Remove from models_runtime navGroup items
        target_cloud_group = 'items:R(["models","ollama","aurencloud"])'
        if target_cloud_group in dwd_mod:
            dwd_mod = dwd_mod.replace(target_cloud_group, 'items:R(["models","ollama"])')
            print("[OK] index-DwdOkR_1.js: Removed aurencloud from models_runtime group")

        # 5C: Remove aurencloud svg icon check
        target_cloud_svg = ':ke.key==="aurencloud"?(a(),o("svg",PY,[...R[1]||(R[1]=[e("rect",{x:"1.5",y:"1.5",width:"15",height:"15",rx:"3.5",stroke:"currentColor","stroke-width":"1.2",fill:"none"}),e("path",{d:"M4.5 5.5L6.5 12.5L9 7.5L11.5 12.5L13.5 5.5",stroke:"currentColor","stroke-width":"1.3","stroke-linecap":"round","stroke-linejoin":"round",fill:"none"})])])):ke.key==="sandbox"'
        if target_cloud_svg in dwd_mod:
            dwd_mod = dwd_mod.replace(target_cloud_svg, ':ke.key==="sandbox"')
            print("[OK] index-DwdOkR_1.js: Removed aurencloud SVG check")

        # 5D: Remove aurencloud section component render
        target_cloud_sec = ',b.value==="aurencloud"?(a(),o("div",BY,[n(Yx)])):m("",!0)'
        if target_cloud_sec in dwd_mod:
            dwd_mod = dwd_mod.replace(target_cloud_sec, '')
            print("[OK] index-DwdOkR_1.js: Removed aurencloud section view")

        if dwd_mod != dwd_content:
            with open(dwd_file, "w", encoding="utf-8") as f:
                f.write(dwd_mod)
            print("[SUCCESS] Wrote modified index-DwdOkR_1.js")

if __name__ == "__main__":
    main()
