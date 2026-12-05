import os
import re

INDEX_PATH = "/tmp/nginx_html/index.html"

CSS_OVERRIDES = """
      /* ============================================================
         AUREN Core Platform — Clean Precision Overrides
         ============================================================ */

      /* 1. Sidebar Logo Contrast: Sharp black in light mode, luminous white in dark mode */
      .aside_box .logo_box .logo {
        filter: brightness(0) !important;
        transition: filter 0.2s ease !important;
      }
      html[theme-mode="dark"] .aside_box .logo_box .logo,
      [theme-mode="dark"] .aside_box .logo_box .logo,
      .dark .aside_box .logo_box .logo {
        filter: none !important;
      }

      /* 2. Model Selector Dropdown: Show only the active model & hide "+ Add Model" */
      .model-selector-add {
        display: none !important;
      }
      .model-selector-content .model-option:not(.selected) {
        display: none !important;
      }

      /* 3. User Profile Dropdown: Remove Help & Docs, GitHub, and Product Tour */
      .dropdown-guide-btn {
        display: none !important;
      }
      .user-dropdown .menu-item:has(.menu-external-icon),
      .user-dropdown .menu-item:has(.menu-github-star-icon),
      .user-dropdown .menu-item:has(.t-icon-logo-github),
      .user-dropdown .menu-item:has(.t-icon-help-circle) {
        display: none !important;
      }
      /* If the divider precedes the removed items */
      .user-dropdown .menu-divider:has(+ .menu-item:has(.menu-external-icon)) {
        display: none !important;
      }

      /* 4. Language Locking: Hide language switcher on /login and in General Settings */
      .header-links,
      .language-switch,
      .language-dropdown {
        display: none !important;
      }
      .general-settings .settings-group > .setting-row:first-child {
        display: none !important;
      }

      /* 5. Settings Modal: Completely remove AUREN Cloud / Auren Cloud nav item */
      .nav-item:has(path[d*="M4.5 5.5L6.5 12.5"]),
      .nav-item:has(path[d*="m4.5 5.5l2 7"]),
      .nav-item[data-key="aurencloud"],
      .nav-item[data-key="aurencloud"] {
        display: none !important;
      }
"""

def main():
    if not os.path.exists(INDEX_PATH):
        print("index.html not found at", INDEX_PATH)
        return

    with open(INDEX_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    # Cache busting for assets
    content = re.sub(r'(/assets/[^"\'>\s]+?\.(?:js|css))(?:\?v=[^"\'>\s]*)?', r'\1?v=auren_v3', content)

    # Inject CSS overrides right before </style> in the head
    if "/* ============================================================\n         AUREN Core Platform — Clean Precision Overrides" not in content:
        target = "</style>"
        pos = content.rfind(target)
        if pos != -1:
            content = content[:pos] + CSS_OVERRIDES + "\n    " + content[pos:]
            print("Injected CSS overrides into index.html")
    else:
        print("CSS overrides already in index.html")

    with open(INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated", INDEX_PATH)

if __name__ == "__main__":
    main()
