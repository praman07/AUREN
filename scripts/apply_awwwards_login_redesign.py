import os

CSS_FILE = "/tmp/nginx_html/assets/Login-CgNCCA0x.css"
INDEX_FILE = "/tmp/nginx_html/index.html"
PROD_INDEX = "/mnt/c/Users/HomePC/Auren V2/AUREN/scripts/production_index.html"

AWWWARDS_CSS = """
/* ============================================================
   AUREN OS — Awwwards-Caliber Minimalist Luxury Login Redesign
   Deep Obsidian / Neural Mesh / Specular Glass Monolith
   ============================================================ */

/* 1. Global Viewport & Ambient Canvas */
.login-layout,
.login-layout[data-v-33323ce4],
html[theme-mode=dark] .login-layout {
  display: flex !important;
  width: 100vw !important;
  min-height: 100vh !important;
  overflow-x: hidden !important;
  overflow-y: auto !important;
  position: relative !important;
  background-color: #030712 !important;
  background-image: 
    radial-gradient(at 12% 18%, rgba(0, 82, 217, 0.42) 0px, transparent 50%),
    radial-gradient(at 88% 82%, rgba(37, 99, 235, 0.32) 0px, transparent 55%),
    radial-gradient(at 50% 45%, rgba(14, 165, 233, 0.14) 0px, transparent 65%),
    radial-gradient(at 85% 15%, rgba(99, 102, 241, 0.25) 0px, transparent 48%),
    linear-gradient(to right, rgba(255, 255, 255, 0.025) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(255, 255, 255, 0.025) 1px, transparent 1px) !important;
  background-size: 100% 100%, 100% 100%, 100% 100%, 100% 100%, 56px 56px, 56px 56px !important;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
}

.login-layout::before {
  content: "" !important;
  position: absolute !important;
  inset: 0 !important;
  background: radial-gradient(circle at 50% 50%, transparent 40%, rgba(3, 7, 18, 0.75) 100%) !important;
  pointer-events: none !important;
  z-index: 1 !important;
}

/* Ambient giant AUREN wireframe watermark */
.login-layout::after {
  content: "AUREN" !important;
  position: absolute !important;
  bottom: -40px !important;
  left: 5% !important;
  font-size: 22vw !important;
  font-weight: 900 !important;
  letter-spacing: 0.15em !important;
  color: transparent !important;
  -webkit-text-stroke: 1.5px rgba(255, 255, 255, 0.025) !important;
  pointer-events: none !important;
  z-index: 1 !important;
  user-select: none !important;
  line-height: 1 !important;
}

/* 2. Neural Nodes & Lasers */
.animated-bg,
.animated-bg[data-v-33323ce4] {
  position: absolute !important;
  inset: 0 !important;
  pointer-events: none !important;
  z-index: 1 !important;
  overflow: hidden !important;
}

.knowledge-node,
.knowledge-node[data-v-33323ce4] {
  background: rgba(0, 82, 217, 0.3) !important;
  border: 1.5px solid rgba(147, 197, 253, 0.6) !important;
  box-shadow: 0 0 20px rgba(0, 82, 217, 0.8), 0 0 40px rgba(59, 130, 246, 0.4), inset 0 0 10px rgba(255, 255, 255, 0.3) !important;
  backdrop-filter: blur(8px) !important;
}

.connection-line,
.connection-line[data-v-33323ce4] {
  stroke: rgba(96, 165, 250, 0.5) !important;
  filter: drop-shadow(0 0 6px rgba(0, 82, 217, 0.8)) !important;
}

/* 3. Header Navigation Bar */
.header-logo,
.header-logo[data-v-33323ce4] {
  position: fixed !important;
  top: 32px !important;
  left: 48px !important;
  z-index: 100 !important;
  display: flex !important;
  align-items: center !important;
  transition: transform 0.3s ease !important;
}

.header-logo:hover {
  transform: translateY(-1px) scale(1.02) !important;
}

.header-logo .logo-image,
.header-logo .logo-image[data-v-33323ce4] {
  width: auto !important;
  height: 42px !important;
  object-fit: contain !important;
  filter: drop-shadow(0 0 20px rgba(0, 82, 217, 0.6)) brightness(1.05) !important;
}

.header-links,
.header-links[data-v-33323ce4] {
  position: fixed !important;
  top: 32px !important;
  right: 48px !important;
  z-index: 100 !important;
  display: flex !important;
  align-items: center !important;
  gap: 14px !important;
}

.language-switch button,
.header-link,
.header-link[data-v-33323ce4] {
  background: rgba(15, 23, 42, 0.75) !important;
  backdrop-filter: blur(20px) !important;
  border: 1px solid rgba(255, 255, 255, 0.12) !important;
  border-radius: 9999px !important;
  color: rgba(255, 255, 255, 0.85) !important;
  padding: 8px 18px !important;
  font-size: 13px !important;
  font-weight: 500 !important;
  letter-spacing: 0.02em !important;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.1) !important;
  transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

.language-switch button:hover,
.header-link:hover {
  background: rgba(0, 82, 217, 0.25) !important;
  border-color: rgba(96, 165, 250, 0.5) !important;
  color: #FFFFFF !important;
  box-shadow: 0 0 25px rgba(0, 82, 217, 0.5) !important;
  transform: translateY(-1px) !important;
}

.language-dropdown {
  background: rgba(10, 15, 28, 0.95) !important;
  backdrop-filter: blur(28px) !important;
  border: 1px solid rgba(255, 255, 255, 0.15) !important;
  border-radius: 14px !important;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.8), 0 0 30px rgba(0, 82, 217, 0.2) !important;
}

/* 4. Left Showcase Section */
.showcase-section,
.showcase-section[data-v-33323ce4] {
  flex: 0 0 52% !important;
  display: flex !important;
  align-items: center !important;
  padding: 120px 40px 100px 64px !important;
  box-sizing: border-box !important;
  position: relative !important;
  z-index: 2 !important;
}

.showcase-content,
.showcase-content[data-v-33323ce4] {
  max-width: 580px !important;
  margin-bottom: 0 !important;
}

.showcase-subtitle,
.showcase-subtitle[data-v-33323ce4] {
  font-size: 38px !important;
  font-weight: 700 !important;
  line-height: 1.18 !important;
  letter-spacing: -0.03em !important;
  color: #FFFFFF !important;
  margin: 0 0 16px !important;
  text-shadow: 0 2px 20px rgba(0, 0, 0, 0.6) !important;
}

.showcase-description,
.showcase-description[data-v-33323ce4] {
  font-size: 16px !important;
  color: rgba(255, 255, 255, 0.72) !important;
  line-height: 1.65 !important;
  letter-spacing: -0.01em !important;
  margin: 0 0 32px !important;
}

/* Feature tags chips */
.feature-tags,
.feature-tags[data-v-33323ce4] {
  display: flex !important;
  gap: 10px !important;
  flex-wrap: wrap !important;
  margin-bottom: 40px !important;
}

.tag,
.tag[data-v-33323ce4] {
  display: inline-flex !important;
  align-items: center !important;
  padding: 8px 18px !important;
  background: rgba(15, 23, 42, 0.6) !important;
  border: 1px solid rgba(255, 255, 255, 0.1) !important;
  border-radius: 9999px !important;
  color: #e2e8f0 !important;
  font-size: 13px !important;
  font-weight: 500 !important;
  letter-spacing: 0.02em !important;
  backdrop-filter: blur(16px) !important;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3) !important;
  transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

.tag:hover {
  background: rgba(0, 82, 217, 0.25) !important;
  border-color: rgba(96, 165, 250, 0.6) !important;
  color: #FFFFFF !important;
  box-shadow: 0 0 25px rgba(0, 82, 217, 0.45) !important;
  transform: translateY(-2px) !important;
}

/* Interactive Swiper / Architecture Frame */
.carousel-container,
.carousel-container[data-v-33323ce4] {
  width: 100% !important;
  margin-top: 20px !important;
}

.screenshot-swiper,
.screenshot-swiper[data-v-33323ce4] {
  border-radius: 20px !important;
  background: rgba(8, 12, 22, 0.75) !important;
  border: 1px solid rgba(255, 255, 255, 0.12) !important;
  box-shadow: 0 25px 60px -10px rgba(0, 0, 0, 0.8), 0 0 40px rgba(0, 82, 217, 0.15) !important;
  backdrop-filter: blur(28px) !important;
}

.slide-content,
.slide-content[data-v-33323ce4] {
  background: transparent !important;
}

/* 5. Right Form Section & Monolithic Glass Card */
.form-section,
.form-section[data-v-33323ce4] {
  flex: 1 !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  padding: 80px 48px !important;
  box-sizing: border-box !important;
  position: relative !important;
  z-index: 2 !important;
}

.form-panel,
.form-panel[data-v-33323ce4] {
  width: 100% !important;
  max-width: 440px !important;
  margin-bottom: 0 !important;
}

.form-card,
.form-card[data-v-33323ce4],
html[theme-mode=dark] .form-card {
  position: relative !important;
  background: rgba(8, 14, 26, 0.82) !important;
  backdrop-filter: blur(36px) saturate(190%) !important;
  -webkit-backdrop-filter: blur(36px) saturate(190%) !important;
  border-radius: 24px !important;
  padding: 44px 38px !important;
  border: 1px solid rgba(255, 255, 255, 0.12) !important;
  box-shadow: 
    0 30px 80px -15px rgba(0, 0, 0, 0.9),
    0 0 50px rgba(0, 82, 217, 0.2),
    inset 0 1px 0 rgba(255, 255, 255, 0.18) !important;
  box-sizing: border-box !important;
}

/* Glowing specular top beam */
.form-card::before {
  content: "" !important;
  position: absolute !important;
  top: 0 !important;
  left: 12% !important;
  right: 12% !important;
  height: 2px !important;
  background: linear-gradient(90deg, transparent, #0052D9 30%, #60a5fa 70%, transparent) !important;
  box-shadow: 0 0 16px rgba(96, 165, 250, 0.9) !important;
  border-radius: 9999px !important;
}

.form-header,
.form-header[data-v-33323ce4] {
  text-align: left !important;
  margin-bottom: 28px !important;
}

.form-title,
.form-title[data-v-33323ce4] {
  font-size: 26px !important;
  font-weight: 700 !important;
  letter-spacing: -0.025em !important;
  color: #FFFFFF !important;
  margin: 0 0 8px !important;
  display: flex !important;
  align-items: center !important;
  gap: 12px !important;
}

.form-welcome,
.form-welcome[data-v-33323ce4] {
  font-size: 14px !important;
  color: rgba(255, 255, 255, 0.62) !important;
  line-height: 1.5 !important;
  margin: 0 !important;
}

/* 6. Form Controls & Inputs */
.form-content .t-form__item {
  margin-bottom: 20px !important;
}

.form-content .t-form__label {
  font-size: 13px !important;
  font-weight: 500 !important;
  color: rgba(255, 255, 255, 0.8) !important;
  margin-bottom: 6px !important;
  letter-spacing: 0.01em !important;
}

.form-content .t-input,
.form-content .t-input__inner {
  background: rgba(255, 255, 255, 0.04) !important;
  border: 1px solid rgba(255, 255, 255, 0.12) !important;
  border-radius: 12px !important;
  color: #FFFFFF !important;
  font-size: 14px !important;
  height: 48px !important;
  transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

.form-content .t-input:hover {
  border-color: rgba(96, 165, 250, 0.5) !important;
  background: rgba(255, 255, 255, 0.06) !important;
}

.form-content .t-input:focus-within,
.form-content .t-input--focused {
  border-color: #0052D9 !important;
  background: rgba(0, 82, 217, 0.08) !important;
  box-shadow: 0 0 0 3px rgba(0, 82, 217, 0.35), 0 0 25px rgba(0, 82, 217, 0.25) !important;
}

.form-content .t-input__inner::placeholder {
  color: rgba(255, 255, 255, 0.35) !important;
}

/* 7. Action Button */
.submit-button,
.submit-button[data-v-33323ce4] {
  height: 50px !important;
  border-radius: 12px !important;
  background: linear-gradient(135deg, #0052D9 0%, #2563eb 55%, #1d4ed8 100%) !important;
  border: 1px solid rgba(255, 255, 255, 0.22) !important;
  color: #FFFFFF !important;
  font-size: 15px !important;
  font-weight: 600 !important;
  letter-spacing: 0.05em !important;
  box-shadow: 0 10px 30px -5px rgba(0, 82, 217, 0.6), 0 0 35px rgba(0, 82, 217, 0.35) !important;
  cursor: pointer !important;
  transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1) !important;
  margin: 24px 0 16px !important;
}

.submit-button:hover {
  background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%) !important;
  box-shadow: 0 14px 40px -5px rgba(0, 82, 217, 0.75), 0 0 50px rgba(37, 99, 235, 0.5) !important;
  transform: translateY(-1.5px) !important;
}

.submit-button:active {
  transform: translateY(0.5px) scale(0.99) !important;
}

/* Register CTA */
.register-cta__divider span {
  background: transparent !important;
  color: rgba(255, 255, 255, 0.45) !important;
  font-size: 12px !important;
}

.register-cta__button {
  border-radius: 12px !important;
  background: rgba(255, 255, 255, 0.04) !important;
  border: 1px solid rgba(255, 255, 255, 0.12) !important;
  color: rgba(255, 255, 255, 0.85) !important;
  height: 46px !important;
  font-size: 14px !important;
  transition: all 0.2s ease !important;
}

.register-cta__button:hover {
  background: rgba(255, 255, 255, 0.08) !important;
  border-color: rgba(255, 255, 255, 0.25) !important;
  color: #FFFFFF !important;
}

/* 8. Feature Checkmarks */
.login-features,
.login-features[data-v-33323ce4] {
  margin-top: 24px !important;
  padding-top: 20px !important;
  border-top: 1px solid rgba(255, 255, 255, 0.08) !important;
}

.login-features .feature-item,
.login-features .feature-item[data-v-33323ce4] {
  color: rgba(255, 255, 255, 0.68) !important;
  font-size: 13px !important;
  margin-bottom: 10px !important;
}

.login-features .feature-icon,
.login-features .feature-icon[data-v-33323ce4] {
  background: rgba(0, 82, 217, 0.25) !important;
  color: #60a5fa !important;
  border: 1px solid rgba(0, 82, 217, 0.45) !important;
  box-shadow: 0 0 12px rgba(0, 82, 217, 0.35) !important;
  border-radius: 50% !important;
  width: 18px !important;
  height: 18px !important;
  font-size: 11px !important;
}

/* 9. Responsive Adjustments */
@media (max-width: 1024px) {
  .login-layout {
    flex-direction: column !important;
  }
  .showcase-section {
    flex: 0 0 auto !important;
    padding: 100px 32px 40px !important;
  }
  .form-section {
    padding: 20px 32px 80px !important;
  }
  .header-logo {
    left: 28px !important;
    top: 24px !important;
  }
  .header-links {
    right: 28px !important;
    top: 24px !important;
  }
}
"""

def update_css():
    if os.path.exists(CSS_FILE):
        with open(CSS_FILE, "r", encoding="utf-8") as f:
            content = f.read()
        # Append our master redesign rules
        content = content + "\n" + AWWWARDS_CSS
        with open(CSS_FILE, "w", encoding="utf-8") as f:
            f.write(content)
        print("Updated Login-CgNCCA0x.css with Awwwards-caliber styles!")

def update_index(path):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        
        # Inject styles into auren-theme-override
        idx = content.find("</style>")
        if idx != -1:
            content = content[:idx] + "\n" + AWWWARDS_CSS + "\n" + content[idx:]
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"Updated {path}")

def main():
    update_css()
    update_index(INDEX_FILE)
    update_index(PROD_INDEX)

if __name__ == "__main__":
    main()
