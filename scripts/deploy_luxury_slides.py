import os

svg1 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600">
  <defs>
    <radialGradient id="rad1" cx="50%" cy="30%" r="70%">
      <stop offset="0%" stop-color="#0e172a"/>
      <stop offset="100%" stop-color="#030712"/>
    </radialGradient>
    <filter id="glow1" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="12" stdDeviation="20" flood-color="#0052D9" flood-opacity="0.35"/>
    </filter>
  </defs>

  <rect width="800" height="600" fill="url(#rad1)"/>
  <circle cx="140" cy="100" r="160" fill="#0052D9" opacity="0.08"/>
  <circle cx="680" cy="500" r="180" fill="#2563eb" opacity="0.06"/>

  <text x="64" y="80" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-size="28" font-weight="700" fill="#f8fafc">Smart Multimodal Parsing</text>
  <text x="64" y="110" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-size="14" fill="#60a5fa">Precision OCR, layout segmentation and table distillation across any document type</text>

  <g filter="url(#glow1)">
    <rect x="64" y="140" width="672" height="410" rx="16" fill="rgba(15, 23, 42, 0.75)" stroke="rgba(255, 255, 255, 0.12)" stroke-width="1.5"/>
  </g>

  <!-- Format Badges -->
  <g transform="translate(84, 170)">
    <rect x="0" y="0" width="80" height="32" rx="8" fill="rgba(0, 82, 217, 0.2)" stroke="#0052D9"/><text x="40" y="21" font-family="sans-serif" font-size="13" font-weight="600" fill="#93c5fd" text-anchor="middle">PDF</text>
    <rect x="95" y="0" width="80" height="32" rx="8" fill="rgba(0, 82, 217, 0.2)" stroke="#0052D9"/><text x="135" y="21" font-family="sans-serif" font-size="13" font-weight="600" fill="#93c5fd" text-anchor="middle">DOCX</text>
    <rect x="190" y="0" width="80" height="32" rx="8" fill="rgba(0, 82, 217, 0.2)" stroke="#0052D9"/><text x="230" y="21" font-family="sans-serif" font-size="13" font-weight="600" fill="#93c5fd" text-anchor="middle">XLSX</text>
    <rect x="285" y="0" width="80" height="32" rx="8" fill="rgba(0, 82, 217, 0.2)" stroke="#0052D9"/><text x="325" y="21" font-family="sans-serif" font-size="13" font-weight="600" fill="#93c5fd" text-anchor="middle">MD</text>
    <rect x="380" y="0" width="80" height="32" rx="8" fill="rgba(0, 82, 217, 0.2)" stroke="#0052D9"/><text x="420" y="21" font-family="sans-serif" font-size="13" font-weight="600" fill="#93c5fd" text-anchor="middle">IMAGE</text>
    <rect x="475" y="0" width="90" height="32" rx="8" fill="rgba(0, 82, 217, 0.2)" stroke="#0052D9"/><text x="520" y="21" font-family="sans-serif" font-size="13" font-weight="600" fill="#93c5fd" text-anchor="middle">AUDIO</text>
  </g>

  <!-- Pipeline Cards -->
  <g transform="translate(94, 230)">
    <rect width="170" height="280" rx="12" fill="rgba(30, 41, 59, 0.6)" stroke="rgba(255, 255, 255, 0.08)"/>
    <text x="85" y="32" font-family="sans-serif" font-size="15" font-weight="600" fill="#f8fafc" text-anchor="middle">Doc Reader Engine</text>
    <line x1="20" y1="55" x2="150" y2="55" stroke="rgba(255, 255, 255, 0.1)"/>
    <rect x="20" y="75" width="130" height="36" rx="6" fill="rgba(0, 82, 217, 0.15)"/><text x="85" y="98" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">Layout Analysis</text>
    <rect x="20" y="125" width="130" height="36" rx="6" fill="rgba(0, 82, 217, 0.15)"/><text x="85" y="148" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">Table Extraction</text>
    <rect x="20" y="175" width="130" height="36" rx="6" fill="rgba(0, 82, 217, 0.15)"/><text x="85" y="198" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">Formula OCR</text>
    <rect x="20" y="225" width="130" height="36" rx="6" fill="rgba(0, 82, 217, 0.15)"/><text x="85" y="248" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">Metadata Tagging</text>
  </g>

  <path d="M280 370 H330" stroke="#38bdf8" stroke-width="3" stroke-dasharray="4 4"/>

  <g transform="translate(345, 230)">
    <rect width="170" height="280" rx="12" fill="rgba(30, 41, 59, 0.6)" stroke="rgba(255, 255, 255, 0.08)"/>
    <text x="85" y="32" font-family="sans-serif" font-size="15" font-weight="600" fill="#f8fafc" text-anchor="middle">Chunking &amp; Vectors</text>
    <line x1="20" y1="55" x2="150" y2="55" stroke="rgba(255, 255, 255, 0.1)"/>
    <rect x="20" y="75" width="130" height="36" rx="6" fill="rgba(0, 82, 217, 0.25)" stroke="#0052D9"/><text x="85" y="98" font-family="sans-serif" font-size="12" fill="#60a5fa" text-anchor="middle">Nemotron-1B Embed</text>
    <rect x="20" y="125" width="130" height="36" rx="6" fill="rgba(0, 82, 217, 0.15)"/><text x="85" y="148" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">BM25 Inverted Index</text>
    <rect x="20" y="175" width="130" height="36" rx="6" fill="rgba(0, 82, 217, 0.15)"/><text x="85" y="198" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">Entity Graph Links</text>
    <rect x="20" y="225" width="130" height="36" rx="6" fill="rgba(0, 82, 217, 0.15)"/><text x="85" y="248" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">Hybrid Fusion</text>
  </g>

  <path d="M530 370 H580" stroke="#38bdf8" stroke-width="3" stroke-dasharray="4 4"/>

  <g transform="translate(595, 230)">
    <rect width="120" height="280" rx="12" fill="rgba(0, 82, 217, 0.2)" stroke="#0052D9" stroke-width="1.5"/>
    <text x="60" y="32" font-family="sans-serif" font-size="15" font-weight="600" fill="#93c5fd" text-anchor="middle">Storage</text>
    <line x1="15" y1="55" x2="105" y2="55" stroke="rgba(255, 255, 255, 0.1)"/>
    <circle cx="60" cy="100" r="26" fill="#0052D9" opacity="0.5"/>
    <text x="60" y="105" font-family="sans-serif" font-size="11" fill="#fff" text-anchor="middle">PGVector</text>
    <circle cx="60" cy="170" r="26" fill="#0052D9" opacity="0.5"/>
    <text x="60" y="175" font-family="sans-serif" font-size="11" fill="#fff" text-anchor="middle">ParadeDB</text>
    <circle cx="60" cy="240" r="26" fill="#0052D9" opacity="0.5"/>
    <text x="60" y="245" font-family="sans-serif" font-size="11" fill="#fff" text-anchor="middle">Redis</text>
  </g>
</svg>'''

svg2 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600">
  <defs>
    <radialGradient id="rad2" cx="50%" cy="30%" r="70%">
      <stop offset="0%" stop-color="#0e172a"/>
      <stop offset="100%" stop-color="#030712"/>
    </radialGradient>
    <filter id="glow2" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="12" stdDeviation="20" flood-color="#0052D9" flood-opacity="0.35"/>
    </filter>
  </defs>

  <rect width="800" height="600" fill="url(#rad2)"/>
  <circle cx="680" cy="120" r="160" fill="#0052D9" opacity="0.08"/>

  <text x="64" y="80" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-size="28" font-weight="700" fill="#f8fafc">Neural Hybrid Search &amp; Embeddings</text>
  <text x="64" y="110" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-size="14" fill="#60a5fa">Dense semantic vectors fused with BM25 keyword matching and knowledge graphs</text>

  <g filter="url(#glow2)">
    <rect x="64" y="140" width="672" height="410" rx="16" fill="rgba(15, 23, 42, 0.75)" stroke="rgba(255, 255, 255, 0.12)" stroke-width="1.5"/>
  </g>

  <g transform="translate(94, 180)">
    <rect width="180" height="180" rx="12" fill="rgba(30, 41, 59, 0.5)" stroke="rgba(0, 82, 217, 0.5)"/>
    <text x="90" y="32" font-family="sans-serif" font-size="14" font-weight="600" fill="#93c5fd" text-anchor="middle">Vector Search</text>
    <text x="90" y="70" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">Dense Embeddings</text>
    <text x="90" y="100" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">Cosine Similarity</text>
    <text x="90" y="130" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">HNSW Indexing</text>
    <rect x="30" y="145" width="120" height="22" rx="4" fill="#0052D9" opacity="0.4"/><text x="90" y="160" font-family="sans-serif" font-size="11" fill="#fff" text-anchor="middle">Nemotron 1B</text>
  </g>

  <g transform="translate(310, 180)">
    <rect width="180" height="180" rx="12" fill="rgba(30, 41, 59, 0.5)" stroke="rgba(14, 165, 233, 0.5)"/>
    <text x="90" y="32" font-family="sans-serif" font-size="14" font-weight="600" fill="#38bdf8" text-anchor="middle">BM25 Keyword</text>
    <text x="90" y="70" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">Exact Match</text>
    <text x="90" y="100" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">TF-IDF Scoring</text>
    <text x="90" y="130" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">BM25 Tokenizer</text>
    <rect x="30" y="145" width="120" height="22" rx="4" fill="#0284c7" opacity="0.4"/><text x="90" y="160" font-family="sans-serif" font-size="11" fill="#fff" text-anchor="middle">ParadeDB Engine</text>
  </g>

  <g transform="translate(526, 180)">
    <rect width="180" height="180" rx="12" fill="rgba(30, 41, 59, 0.5)" stroke="rgba(99, 102, 241, 0.5)"/>
    <text x="90" y="32" font-family="sans-serif" font-size="14" font-weight="600" fill="#a5b4fc" text-anchor="middle">Knowledge Graph</text>
    <text x="90" y="70" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">Entity Extraction</text>
    <text x="90" y="100" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">Relation Triples</text>
    <text x="90" y="130" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">Multi-Hop Paths</text>
    <rect x="30" y="145" width="120" height="22" rx="4" fill="#4f46e5" opacity="0.4"/><text x="90" y="160" font-family="sans-serif" font-size="11" fill="#fff" text-anchor="middle">Semantic Triples</text>
  </g>

  <g transform="translate(94, 390)">
    <rect width="612" height="130" rx="12" fill="rgba(0, 82, 217, 0.15)" stroke="#0052D9" stroke-width="1.5"/>
    <text x="306" y="35" font-family="sans-serif" font-size="16" font-weight="700" fill="#f8fafc" text-anchor="middle">Reciprocal Rank Fusion (RRF) &amp; Cross-Encoder Reranking</text>
    <text x="306" y="65" font-family="sans-serif" font-size="13" fill="#93c5fd" text-anchor="middle">Dynamic score weighting, deduplication, and context window compression</text>
    <rect x="180" y="85" width="252" height="30" rx="6" fill="#0052D9"/><text x="306" y="105" font-family="sans-serif" font-size="12" font-weight="600" fill="#fff" text-anchor="middle">Top-K Highly Relevant Context</text>
  </g>
</svg>'''

svg3 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600">
  <defs>
    <radialGradient id="rad3" cx="50%" cy="30%" r="70%">
      <stop offset="0%" stop-color="#0e172a"/>
      <stop offset="100%" stop-color="#030712"/>
    </radialGradient>
    <filter id="glow3" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="12" stdDeviation="20" flood-color="#0052D9" flood-opacity="0.35"/>
    </filter>
  </defs>

  <rect width="800" height="600" fill="url(#rad3)"/>
  <circle cx="200" cy="500" r="160" fill="#0052D9" opacity="0.08"/>

  <text x="64" y="80" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-size="28" font-weight="700" fill="#f8fafc">Autonomous Crawl4AI Intelligence</text>
  <text x="64" y="110" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-size="14" fill="#60a5fa">Local headless browser crawling, markdown extraction and web intelligence mesh</text>

  <g filter="url(#glow3)">
    <rect x="64" y="140" width="672" height="410" rx="16" fill="rgba(15, 23, 42, 0.75)" stroke="rgba(255, 255, 255, 0.12)" stroke-width="1.5"/>
  </g>

  <g transform="translate(94, 210)">
    <rect width="170" height="220" rx="12" fill="rgba(30, 41, 59, 0.6)" stroke="rgba(255, 255, 255, 0.08)"/>
    <text x="85" y="32" font-family="sans-serif" font-size="14" font-weight="600" fill="#f8fafc" text-anchor="middle">Web Targets</text>
    <line x1="20" y1="50" x2="150" y2="50" stroke="rgba(255, 255, 255, 0.1)"/>
    <rect x="15" y="70" width="140" height="30" rx="6" fill="rgba(0, 82, 217, 0.15)"/><text x="85" y="90" font-family="sans-serif" font-size="11" fill="#cbd5e1" text-anchor="middle">https://target.com</text>
    <rect x="15" y="115" width="140" height="30" rx="6" fill="rgba(0, 82, 217, 0.15)"/><text x="85" y="135" font-family="sans-serif" font-size="11" fill="#cbd5e1" text-anchor="middle">SPAs &amp; React Apps</text>
    <rect x="15" y="160" width="140" height="30" rx="6" fill="rgba(0, 82, 217, 0.15)"/><text x="85" y="180" font-family="sans-serif" font-size="11" fill="#cbd5e1" text-anchor="middle">Dynamic JS Views</text>
  </g>

  <path d="M280 320 H330" stroke="#38bdf8" stroke-width="3" stroke-dasharray="4 4"/>

  <g transform="translate(345, 190)">
    <rect width="200" height="260" rx="12" fill="rgba(0, 82, 217, 0.2)" stroke="#0052D9" stroke-width="1.5"/>
    <text x="100" y="35" font-family="sans-serif" font-size="15" font-weight="700" fill="#93c5fd" text-anchor="middle">Crawl4AI Core (Local)</text>
    <line x1="20" y1="55" x2="180" y2="55" stroke="rgba(255, 255, 255, 0.1)"/>
    <text x="100" y="90" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">Headless Chromium Engine</text>
    <text x="100" y="125" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">Smart DOM Pruning</text>
    <text x="100" y="160" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">Anti-Bot Resilience</text>
    <rect x="25" y="190" width="150" height="36" rx="6" fill="#0052D9"/><text x="100" y="213" font-family="sans-serif" font-size="12" font-weight="600" fill="#fff" text-anchor="middle">Fast Zero-Cost Runs</text>
  </g>

  <path d="M560 320 H600" stroke="#38bdf8" stroke-width="3" stroke-dasharray="4 4"/>

  <g transform="translate(615, 210)">
    <rect width="100" height="220" rx="12" fill="rgba(30, 41, 59, 0.6)" stroke="rgba(255, 255, 255, 0.08)"/>
    <text x="50" y="32" font-family="sans-serif" font-size="14" font-weight="600" fill="#f8fafc" text-anchor="middle">Output</text>
    <line x1="15" y1="50" x2="85" y2="50" stroke="rgba(255, 255, 255, 0.1)"/>
    <rect x="10" y="70" width="80" height="30" rx="6" fill="rgba(0, 82, 217, 0.2)"/><text x="50" y="90" font-family="sans-serif" font-size="11" fill="#93c5fd" text-anchor="middle">Markdown</text>
    <rect x="10" y="115" width="80" height="30" rx="6" fill="rgba(0, 82, 217, 0.2)"/><text x="50" y="135" font-family="sans-serif" font-size="11" fill="#93c5fd" text-anchor="middle">JSON Data</text>
    <rect x="10" y="160" width="80" height="30" rx="6" fill="rgba(0, 82, 217, 0.2)"/><text x="50" y="180" font-family="sans-serif" font-size="11" fill="#93c5fd" text-anchor="middle">Agent Feed</text>
  </g>
</svg>'''

svg4 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600">
  <defs>
    <radialGradient id="rad4" cx="50%" cy="30%" r="70%">
      <stop offset="0%" stop-color="#0e172a"/>
      <stop offset="100%" stop-color="#030712"/>
    </radialGradient>
    <filter id="glow4" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="12" stdDeviation="20" flood-color="#0052D9" flood-opacity="0.35"/>
    </filter>
  </defs>

  <rect width="800" height="600" fill="url(#rad4)"/>
  <circle cx="400" cy="100" r="180" fill="#0052D9" opacity="0.08"/>

  <text x="64" y="80" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-size="28" font-weight="700" fill="#f8fafc">Autonomous ReAct Agents &amp; Tool Mesh</text>
  <text x="64" y="110" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-size="14" fill="#60a5fa">Multi-step reasoning, plan-execute loops, and MCP tools powered by NVIDIA Nemotron</text>

  <g filter="url(#glow4)">
    <rect x="64" y="140" width="672" height="410" rx="16" fill="rgba(15, 23, 42, 0.75)" stroke="rgba(255, 255, 255, 0.12)" stroke-width="1.5"/>
  </g>

  <g transform="translate(94, 200)">
    <rect width="170" height="130" rx="12" fill="rgba(30, 41, 59, 0.6)" stroke="rgba(0, 82, 217, 0.4)"/>
    <text x="85" y="35" font-family="sans-serif" font-size="15" font-weight="700" fill="#93c5fd" text-anchor="middle">1. Thought &amp; Plan</text>
    <text x="85" y="70" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">Deconstruct Goal</text>
    <text x="85" y="95" font-family="sans-serif" font-size="12" fill="#cbd5e1" text-anchor="middle">Nemotron Reasoning</text>
  </g>

  <path d="M280 265 H330" stroke="#38bdf8" stroke-width="3"/>

  <g transform="translate(345, 180)">
    <rect width="200" height="170" rx="12" fill="rgba(0, 82, 217, 0.2)" stroke="#0052D9" stroke-width="1.5"/>
    <text x="100" y="35" font-family="sans-serif" font-size="15" font-weight="700" fill="#93c5fd" text-anchor="middle">2. Tool Execution</text>
    <rect x="25" y="60" width="150" height="28" rx="6" fill="rgba(0, 82, 217, 0.3)"/><text x="100" y="79" font-family="sans-serif" font-size="11" fill="#fff" text-anchor="middle">Crawl4AI Web Scraper</text>
    <rect x="25" y="95" width="150" height="28" rx="6" fill="rgba(0, 82, 217, 0.3)"/><text x="100" y="114" font-family="sans-serif" font-size="11" fill="#fff" text-anchor="middle">SQL Database Query</text>
    <rect x="25" y="130" width="150" height="28" rx="6" fill="rgba(0, 82, 217, 0.3)"/><text x="100" y="149" font-family="sans-serif" font-size="11" fill="#fff" text-anchor="middle">Model Context Protocol</text>
  </g>

  <path d="M560 265 H610" stroke="#38bdf8" stroke-width="3"/>

  <g transform="translate(625, 200)">
    <rect width="90" height="130" rx="12" fill="rgba(30, 41, 59, 0.6)" stroke="rgba(0, 82, 217, 0.4)"/>
    <text x="45" y="35" font-family="sans-serif" font-size="13" font-weight="700" fill="#93c5fd" text-anchor="middle">3. Observe</text>
    <text x="45" y="70" font-family="sans-serif" font-size="11" fill="#cbd5e1" text-anchor="middle">Evaluate</text>
    <text x="45" y="95" font-family="sans-serif" font-size="11" fill="#cbd5e1" text-anchor="middle">Synthesize</text>
  </g>

  <g transform="translate(94, 385)">
    <rect width="621" height="120" rx="12" fill="rgba(15, 23, 42, 0.8)" stroke="rgba(255, 255, 255, 0.1)"/>
    <text x="310" y="35" font-family="sans-serif" font-size="15" font-weight="700" fill="#f8fafc" text-anchor="middle">Enterprise Autonomous Automations &amp; Triggers</text>
    <text x="310" y="65" font-family="sans-serif" font-size="12" fill="#93c5fd" text-anchor="middle">Scheduled crons, event-driven triggers, and continuous multi-agent execution</text>
    <rect x="210" y="80" width="200" height="26" rx="6" fill="#0052D9"/><text x="310" y="98" font-family="sans-serif" font-size="11" font-weight="600" fill="#fff" text-anchor="middle">Active Agent Automation</text>
  </g>
</svg>'''

pairs = [
    ('/tmp/nginx_html/assets/screenshot-1-CMt0bpMU.svg', svg1),
    ('/tmp/nginx_html/assets/screenshot-2-Cv-EZO8I.svg', svg2),
    ('/tmp/nginx_html/assets/screenshot-3-CmqAqVEt.svg', svg3),
    ('/tmp/nginx_html/assets/screenshot-4-Co67p2yg.svg', svg4),
    ('/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/src/assets/img/screenshot-1.svg', svg1),
    ('/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/src/assets/img/screenshot-2.svg', svg2),
    ('/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/src/assets/img/screenshot-3.svg', svg3),
    ('/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/src/assets/img/screenshot-4.svg', svg4),
    ('/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/dist/assets/screenshot-1-CMt0bpMU.svg', svg1),
    ('/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/dist/assets/screenshot-2-Cv-EZO8I.svg', svg2),
    ('/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/dist/assets/screenshot-3-CmqAqVEt.svg', svg3),
    ('/mnt/c/Users/HomePC/Auren V2/AUREN/frontend/dist/assets/screenshot-4-Co67p2yg.svg', svg4)
]

for p, s in pairs:
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f:
        f.write(s)
    print('Updated svg at', p)
