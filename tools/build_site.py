#!/usr/bin/env python3
"""
Build script for hummbl-ani edge surface (ani.hummbl.dev).
Compiles Artificial Narrow Intelligence (ANI) taxonomy, bounded-domain system design patterns,
evaluation criteria, and interactive task contract validator into a zero-dependency static SPA with JSON CDN endpoints.
"""

import json
import os
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PUBLIC_DIR = REPO_ROOT / "public"
API_DIR = PUBLIC_DIR / "api"

ANI_DATA = {
    "title": "HUMMBL ANI — Artificial Narrow Intelligence",
    "version": "0.1.0",
    "subdomain": "ani.hummbl.dev",
    "status": "active",
    "thesis": "Artificial narrow intelligence taxonomy, evaluation notes, and bounded-domain system design. Defines the ANI tier in HUMMBL's intelligence taxonomy with stdlib-only, dependency-free, and embeddable principles.",
    "conceptual_vocabulary": [
        {"term": "Governance", "definition": "The framework of receipts, identity, roles, laws, and evidence that governs agent actions."},
        {"term": "Receipt", "definition": "A structured, signed record that an action affecting shared state occurred."},
        {"term": "Admission", "definition": "The gated process by which candidate state becomes durable state."},
        {"term": "Krineia", "definition": "The append-only, SHA-256-chained receipt system that proves governance happened."}
    ],
    "principles": [
        {"id": "PRIN-1", "name": "Stdlib-First", "desc": "Prefer Python stdlib over third-party dependencies where possible."},
        {"id": "PRIN-2", "name": "Proven Before Shipped", "desc": "Primitives are extracted from production use, not purely theoretical."},
        {"id": "PRIN-3", "name": "Receipts-First", "desc": "Agents post verifiable evidence before claiming task completion."},
        {"id": "PRIN-4", "name": "Fast-Fail, Never Hang", "desc": "Systems degrade gracefully under strict timeouts rather than blocking indefinitely."},
        {"id": "PRIN-5", "name": "Provider-Neutral", "desc": "Root governance is model-, provider-, and vendor-neutral."},
        {"id": "PRIN-6", "name": "No AI Attribution", "desc": "AI agents may assist but must not be credited in Git commit authorship metadata."}
    ],
    "primitives": [
        {
            "id": "PRIM-01",
            "name": "ANI Taxonomy Definitions",
            "category": "Classification",
            "summary": "Formal classification of narrow AI systems across perception, structured reasoning, schema extraction, and bounded actuation with zero emergent agency."
        },
        {
            "id": "PRIM-02",
            "name": "Evaluation Criteria for Narrow AI",
            "category": "Evaluation",
            "summary": "Deterministic benchmarks measuring task precision, recall, error bounds, zero-hallucination thresholds, and strict latency SLA guarantees."
        },
        {
            "id": "PRIM-03",
            "name": "Bounded-Domain System Design Patterns",
            "category": "Architecture",
            "summary": "Pure-function task contracts, isolated sandboxing, fail-closed timeouts, and dual-receipt pre/post execution assertions."
        }
    ],
    "patterns": [
        {
            "id": "PAT-1",
            "name": "Pure-Function Task Contracts",
            "summary": "Every narrow agent operates as an idempotent transformation f(InputSchema) -> OutputSchema with no hidden global state mutations."
        },
        {
            "id": "PAT-2",
            "name": "Guarded Sandbox Enclosure",
            "summary": "Strict OS cgroup limits on memory, compute, and disk I/O, coupled with zero unrestricted egress networking."
        },
        {
            "id": "PAT-3",
            "name": "Dual-Receipt Verification",
            "summary": "Task begins with an admission claim receipt and closes with an SHA-256 evidence receipt verifying output schema conformance."
        },
        {
            "id": "PAT-4",
            "name": "Fail-Closed Degradation",
            "summary": "On timeout, unparseable input, or schema mismatch, the system halts immediately and emits a signed failure receipt rather than hallucinating."
        }
    ],
    "archetypes": [
        {
            "id": "linter",
            "name": "Code Linter & AST Analyzer",
            "default_sla_ms": 150,
            "max_mem_mb": 64,
            "risk_profile": "Very Low",
            "description": "Parses source code into AST, enforces lint rules, and returns deterministic diagnostic JSON."
        },
        {
            "id": "sql_sanitizer",
            "name": "SQL Query Sanitizer & Plan Verifier",
            "default_sla_ms": 80,
            "max_mem_mb": 32,
            "risk_profile": "Low",
            "description": "Validates SQL AST, strips unsafe injection vectors, and asserts read-only query semantics."
        },
        {
            "id": "ner_masker",
            "name": "PII & Entity Masker",
            "default_sla_ms": 250,
            "max_mem_mb": 128,
            "risk_profile": "Medium",
            "description": "Identifies sensitive personal identifiers and masks them with cryptographic HMAC tokens."
        },
        {
            "id": "anomaly_detector",
            "name": "Time-Series Anomaly Detector",
            "default_sla_ms": 400,
            "max_mem_mb": 256,
            "risk_profile": "Medium",
            "description": "Calculates rolling Z-scores and IQR bounds across telemetry streams to flag outliers."
        }
    ]
}

def generate_html(data):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>HUMMBL ANI — Artificial Narrow Intelligence Taxonomy &amp; Design</title>
  <meta name="description" content="Artificial narrow intelligence taxonomy, evaluation notes, and bounded-domain system design at ani.hummbl.dev">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='20' fill='%2312633c'/><text x='50' y='65' font-size='42' font-family='monospace' font-weight='bold' fill='%23ffffff' text-anchor='middle'>ANI</text></svg>">
  <style>
    :root {{
      --grove: #12633c;
      --verderer: #1b7a3d;
      --light-green: #eaf5ee;
      --bg: #0b0f17;
      --card-bg: #111827;
      --card-border: #1f2937;
      --text: #f3f4f6;
      --text-muted: #9ca3af;
      --accent: #10b981;
      --warning: #f59e0b;
      --danger: #ef4444;
      --code-bg: #030712;
      --font: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", monospace;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: var(--bg);
      color: var(--text);
      font-family: var(--font);
      line-height: 1.6;
      padding-bottom: 60px;
    }}
    header {{
      background: linear-gradient(180deg, rgba(18, 99, 60, 0.4) 0%, rgba(11, 15, 23, 0) 100%);
      border-bottom: 1px solid var(--card-border);
      padding: 32px 24px;
    }}
    .container {{
      max-width: 1200px;
      margin: 0 auto;
      padding: 0 16px;
    }}
    .header-content {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 16px;
    }}
    .title-group h1 {{
      font-size: 28px;
      font-weight: 800;
      letter-spacing: -0.5px;
      display: flex;
      align-items: center;
      gap: 10px;
      color: #fff;
    }}
    .badge {{
      display: inline-block;
      padding: 3px 10px;
      border-radius: 9999px;
      font-size: 12px;
      font-weight: 600;
      font-family: var(--font-mono);
      background: var(--grove);
      color: #fff;
      border: 1px solid var(--accent);
    }}
    .subhead {{
      color: var(--text-muted);
      font-size: 15px;
      margin-top: 6px;
    }}
    .meta-bar {{
      display: flex;
      gap: 12px;
      flex-wrap: wrap;
    }}
    .stat-pill {{
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      padding: 6px 14px;
      border-radius: 8px;
      font-size: 13px;
      font-family: var(--font-mono);
    }}
    .stat-pill span {{
      color: var(--accent);
      font-weight: bold;
    }}
    nav.tabs {{
      display: flex;
      gap: 8px;
      margin: 24px 0 32px;
      border-bottom: 1px solid var(--card-border);
      overflow-x: auto;
      padding-bottom: 8px;
    }}
    .tab-btn {{
      background: transparent;
      border: 1px solid transparent;
      color: var(--text-muted);
      font-size: 14px;
      font-weight: 600;
      padding: 8px 18px;
      border-radius: 6px;
      cursor: pointer;
      transition: all 0.2s;
    }}
    .tab-btn:hover {{
      color: var(--text);
      background: rgba(255, 255, 255, 0.05);
    }}
    .tab-btn.active {{
      background: var(--grove);
      color: #fff;
      border-color: var(--verderer);
    }}
    .tab-pane {{
      display: none;
    }}
    .tab-pane.active {{
      display: block;
    }}
    .card {{
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      border-radius: 12px;
      padding: 24px;
      margin-bottom: 24px;
    }}
    .card h2 {{
      font-size: 20px;
      margin-bottom: 16px;
      color: #fff;
      display: flex;
      align-items: center;
      gap: 8px;
    }}
    .hero-banner {{
      background: linear-gradient(135deg, rgba(18, 99, 60, 0.25) 0%, rgba(17, 24, 39, 0.8) 100%);
      border: 1px solid var(--verderer);
      border-radius: 12px;
      padding: 24px;
      margin-bottom: 24px;
    }}
    .hero-banner p.thesis {{
      font-size: 16px;
      font-weight: 500;
      color: #e5e7eb;
      font-style: italic;
      border-left: 4px solid var(--accent);
      padding-left: 16px;
      margin: 12px 0;
    }}
    .grid-2 {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
      gap: 20px;
    }}
    .grid-3 {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      gap: 20px;
    }}
    .rule-item {{
      background: rgba(3, 7, 18, 0.6);
      border: 1px solid var(--card-border);
      padding: 18px;
      border-radius: 8px;
    }}
    .rule-item h3 {{
      font-size: 15px;
      font-family: var(--font-mono);
      color: var(--accent);
      margin-bottom: 6px;
    }}
    .rule-item p {{
      font-size: 14px;
      color: var(--text-muted);
    }}
    /* Validator Form */
    .val-form {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      gap: 20px;
      margin-bottom: 24px;
    }}
    .form-group {{
      display: flex;
      flex-direction: column;
      gap: 8px;
    }}
    label {{
      font-size: 14px;
      font-weight: 600;
      color: #e5e7eb;
    }}
    select, input[type="range"], input[type="number"], input[type="text"] {{
      background: var(--code-bg);
      border: 1px solid var(--card-border);
      color: #fff;
      padding: 10px 12px;
      border-radius: 6px;
      font-size: 14px;
    }}
    .range-wrap {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}
    .range-val {{
      font-family: var(--font-mono);
      font-size: 14px;
      font-weight: bold;
      color: var(--accent);
      width: 55px;
    }}
    .result-box {{
      background: var(--code-bg);
      border: 1px solid var(--card-border);
      border-radius: 8px;
      padding: 20px;
      font-family: var(--font-mono);
      font-size: 13px;
      white-space: pre-wrap;
      overflow-x: auto;
    }}
    .decision-banner {{
      padding: 12px 18px;
      border-radius: 6px;
      font-weight: bold;
      font-size: 16px;
      margin-bottom: 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}
    .status-pass {{
      background: rgba(16, 185, 129, 0.2);
      border: 1px solid var(--accent);
      color: #34d399;
    }}
    .status-fail {{
      background: rgba(239, 68, 68, 0.2);
      border: 1px solid var(--danger);
      color: #f87171;
    }}
    footer {{
      margin-top: 48px;
      text-align: center;
      color: var(--text-muted);
      font-size: 13px;
      border-top: 1px solid var(--card-border);
      padding-top: 24px;
    }}
  </style>
</head>
<body>
  <header>
    <div class="container header-content">
      <div class="title-group">
        <h1>
          <span>HUMMBL ANI</span>
          <span class="badge">ani.hummbl.dev</span>
        </h1>
        <p class="subhead">Artificial Narrow Intelligence Taxonomy &bull; Bounded-Domain System Design &bull; Task Contract Validator</p>
      </div>
      <div class="meta-bar">
        <div class="stat-pill">Primitives: <span>3 Core</span></div>
        <div class="stat-pill">Patterns: <span>4 Bounded</span></div>
        <div class="stat-pill">Principles: <span>6 Enforced</span></div>
        <div class="stat-pill">Cost Floor: <span>$0 Marginal</span></div>
      </div>
    </div>
  </header>

  <main class="container">
    <nav class="tabs">
      <button class="tab-btn active" onclick="openTab(event, 'tab-overview')">Taxonomy &amp; Principles</button>
      <button class="tab-btn" onclick="openTab(event, 'tab-primitives')">Core Primitives &amp; Patterns</button>
      <button class="tab-btn" onclick="openTab(event, 'tab-validator')">Task Contract Validator</button>
      <button class="tab-btn" onclick="openTab(event, 'tab-vocabulary')">Vocabulary &amp; Krineia</button>
      <button class="tab-btn" onclick="openTab(event, 'tab-api')">JSON CDN Endpoints</button>
    </nav>

    <!-- Tab 1: Overview -->
    <div id="tab-overview" class="tab-pane active">
      <div class="hero-banner">
        <h2>ANI Tier Thesis</h2>
        <p class="thesis">"{data['thesis']}"</p>
        <p style="color: var(--text-muted); font-size: 14px;">Defines the foundational tier of narrow AI systems: task-bounded, zero emergent agency, and provably verifiable.</p>
      </div>

      <div class="card">
        <h2>6 Foundational Design Principles</h2>
        <div class="grid-2">
          {"".join([f'''<div class="rule-item">
            <h3>{p["id"]} &bull; {p["name"]}</h3>
            <p>{p["desc"]}</p>
          </div>''' for p in data["principles"]])}
        </div>
      </div>
    </div>

    <!-- Tab 2: Primitives & Patterns -->
    <div id="tab-primitives" class="tab-pane">
      <div class="card">
        <h2>3 Core Governance Primitives</h2>
        <div class="grid-3">
          {"".join([f'''<div class="rule-item">
            <span style="font-family: var(--font-mono); font-size: 11px; color: var(--accent);">{p["category"].upper()}</span>
            <h3 style="font-size: 16px; margin: 4px 0 8px;">{p["id"]}: {p["name"]}</h3>
            <p>{p["summary"]}</p>
          </div>''' for p in data["primitives"]])}
        </div>
      </div>

      <div class="card">
        <h2>4 Bounded-Domain System Design Patterns</h2>
        <div class="grid-2">
          {"".join([f'''<div class="rule-item">
            <h3>{pat["id"]} &bull; {pat["name"]}</h3>
            <p>{pat["summary"]}</p>
          </div>''' for pat in data["patterns"]])}
        </div>
      </div>
    </div>

    <!-- Tab 3: Validator -->
    <div id="tab-validator" class="tab-pane">
      <div class="card">
        <h2>Interactive Task Contract &amp; SLA Validator</h2>
        <p style="color: var(--text-muted); font-size: 14px; margin-bottom: 20px;">
          Evaluate whether a narrow intelligence task configuration meets bounded-domain standards and generate an instant Krineia admission receipt.
        </p>

        <div class="val-form">
          <div class="form-group">
            <label for="val-arch">Task Archetype</label>
            <select id="val-arch" onchange="loadArchetype()">
              {"".join([f'<option value="{a["id"]}">{a["name"]} ({a["risk_profile"]} Risk)</option>' for a in data["archetypes"]])}
            </select>
          </div>

          <div class="form-group">
            <label>Observed Latency (ms): <span id="val-lat-label" class="range-val">95 ms</span></label>
            <div class="range-wrap">
              <input type="range" id="val-lat" min="10" max="600" value="95" oninput="updateLat(this.value); runValidation()">
            </div>
          </div>

          <div class="form-group">
            <label>Memory Footprint (MB): <span id="val-mem-label" class="range-val">48 MB</span></label>
            <div class="range-wrap">
              <input type="range" id="val-mem" min="10" max="512" value="48" oninput="updateMem(this.value); runValidation()">
            </div>
          </div>

          <div class="form-group">
            <label for="val-schema">I/O Schema Conformance</label>
            <select id="val-schema" onchange="runValidation()">
              <option value="strict">Strict (100% JSON Schema validated)</option>
              <option value="partial">Partial (Soft parse / fallback)</option>
              <option value="failed">Failed (Schema mismatch / Uncaught)</option>
            </select>
          </div>

          <div class="form-group">
            <label for="val-network">Network Egress Sandboxing</label>
            <select id="val-network" onchange="runValidation()">
              <option value="isolated">Isolated (Zero outbound network access)</option>
              <option value="allowlisted">Allowlisted (Explicit CIDR endpoints)</option>
              <option value="unbounded">Unbounded (Open internet egress)</option>
            </select>
          </div>

          <div class="form-group">
            <label for="val-determinism">Determinism Verification</label>
            <select id="val-determinism" onchange="runValidation()">
              <option value="pure">Pure Deterministic (f(x) == f(x))</option>
              <option value="pseudo">Pseudo-Deterministic (Bounded jitter)</option>
              <option value="stochastic">Stochastic / Non-deterministic</option>
            </select>
          </div>
        </div>

        <div id="val-status-container"></div>
        <div class="result-box" id="val-receipt-box"></div>
      </div>
    </div>

    <!-- Tab 4: Vocabulary -->
    <div id="tab-vocabulary" class="tab-pane">
      <div class="card">
        <h2>Conceptual Vocabulary</h2>
        <div class="grid-2">
          {"".join([f'''<div class="rule-item">
            <h3>{v["term"]}</h3>
            <p>{v["definition"]}</p>
          </div>''' for v in data["conceptual_vocabulary"]])}
        </div>
      </div>
    </div>

    <!-- Tab 5: API Endpoints -->
    <div id="tab-api" class="tab-pane">
      <div class="card">
        <h2>Machine-Readable CDN Schemas</h2>
        <p style="color: var(--text-muted); font-size: 14px; margin-bottom: 16px;">
          Fast, zero-marginal-cost JSON CDN endpoints hosted directly at the Cloudflare edge:
        </p>
        <ul style="margin-left: 20px; font-family: var(--font-mono); font-size: 14px; line-height: 2;">
          <li><a href="/api/data.json" target="_blank" style="color: var(--accent);">/api/data.json</a> &mdash; Master ANI taxonomy specification</li>
          <li><a href="/api/primitives.json" target="_blank" style="color: var(--accent);">/api/primitives.json</a> &mdash; 3 Core Primitives &amp; 4 Bounded Patterns</li>
          <li><a href="/api/archetypes.json" target="_blank" style="color: var(--accent);">/api/archetypes.json</a> &mdash; Pre-configured narrow task profiles</li>
        </ul>
      </div>
    </div>
  </main>

  <footer>
    <div class="container">
      HUMMBL ANI &bull; Artificial Narrow Intelligence Taxonomy &bull; <a href="https://hummbl.dev" style="color: var(--accent); text-decoration: none;">hummbl.dev</a>
    </div>
  </footer>

  <script>
    const ARCHETYPES = {json.dumps(data["archetypes"])};

    function openTab(evt, tabName) {{
      const panes = document.getElementsByClassName("tab-pane");
      for (let i = 0; i < panes.length; i++) panes[i].classList.remove("active");
      const btns = document.getElementsByClassName("tab-btn");
      for (let i = 0; i < btns.length; i++) btns[i].classList.remove("active");
      document.getElementById(tabName).classList.add("active");
      evt.currentTarget.classList.add("active");
    }}

    function updateLat(val) {{
      document.getElementById("val-lat-label").innerText = val + " ms";
    }}

    function updateMem(val) {{
      document.getElementById("val-mem-label").innerText = val + " MB";
    }}

    function loadArchetype() {{
      const id = document.getElementById("val-arch").value;
      const arch = ARCHETYPES.find(a => a.id === id);
      if (arch) {{
        document.getElementById("val-lat").value = Math.round(arch.default_sla_ms * 0.7);
        updateLat(Math.round(arch.default_sla_ms * 0.7));
        document.getElementById("val-mem").value = Math.round(arch.max_mem_mb * 0.75);
        updateMem(Math.round(arch.max_mem_mb * 0.75));
        runValidation();
      }}
    }}

    function runValidation() {{
      const archId = document.getElementById("val-arch").value;
      const arch = ARCHETYPES.find(a => a.id === archId) || ARCHETYPES[0];
      const lat = parseInt(document.getElementById("val-lat").value, 10);
      const mem = parseInt(document.getElementById("val-mem").value, 10);
      const schema = document.getElementById("val-schema").value;
      const network = document.getElementById("val-network").value;
      const determinism = document.getElementById("val-determinism").value;

      const violations = [];
      let status = "PASS";

      if (lat > arch.default_sla_ms) {{
        status = "FAIL";
        violations.push(`LATENCY_SLA_BREACH_${{lat}}MS_GT_${{arch.default_sla_ms}}MS`);
      }}
      if (mem > arch.max_mem_mb) {{
        status = "FAIL";
        violations.push(`MEMORY_LIMIT_BREACH_${{mem}}MB_GT_${{arch.max_mem_mb}}MB`);
      }}
      if (schema !== "strict") {{
        status = "FAIL";
        violations.push(`SCHEMA_CONFORMANCE_INVALID_${{schema.toUpperCase()}}`);
      }}
      if (network === "unbounded") {{
        status = "FAIL";
        violations.push("UNBOUNDED_EGRESS_NETWORK_ACCESS_FORBIDDEN");
      }}
      if (determinism === "stochastic") {{
        status = "FAIL";
        violations.push("STOCHASTIC_EXECUTION_FORBIDDEN_IN_ANI_BOUNDS");
      }}

      if (status === "PASS") {{
        violations.push("BOUNDED_DOMAIN_CONSTITUTIONAL_AFFIRMATION");
        violations.push("SANDBOX_ENCLOSURE_VERIFIED");
      }}

      const receipt = {{
        "receipt_id": "krn_" + Math.random().toString(36).substring(2, 10),
        "protocol": "KRINEIA_V1",
        "task_archetype": arch.name,
        "evaluation_status": status,
        "observed_metrics": {{
          "latency_ms": lat,
          "sla_target_ms": arch.default_sla_ms,
          "memory_mb": mem,
          "max_memory_mb": arch.max_mem_mb,
          "schema_conformance": schema,
          "network_isolation": network,
          "determinism": determinism
        }},
        "reasons": violations,
        "krineia_chain_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "timestamp": new Date().toISOString()
      }};

      const container = document.getElementById("val-status-container");
      let bannerClass = status === "PASS" ? "status-pass" : "status-fail";

      container.innerHTML = `<div class="decision-banner ${{bannerClass}}">
        <span>CONTRACT STATUS: ${{status}}</span>
        <span style="font-size: 13px; font-weight: normal; font-family: var(--font-mono);">${{violations[0]}}</span>
      </div>`;

      document.getElementById("val-receipt-box").innerText = JSON.stringify(receipt, null, 2);
    }}

    // Initial run
    runValidation();
  </script>
</body>
</html>
"""

def build():
    print("[*] Building hummbl-ani static SPA and JSON CDN endpoints...")
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)
    API_DIR.mkdir(parents=True, exist_ok=True)

    # 1. index.html
    html_content = generate_html(ANI_DATA)
    (PUBLIC_DIR / "index.html").write_text(html_content, encoding="utf-8")
    print(f"    - public/index.html ({len(html_content)} bytes)")

    # 2. JSON APIs
    (API_DIR / "data.json").write_text(json.dumps(ANI_DATA, indent=2), encoding="utf-8")
    (API_DIR / "primitives.json").write_text(json.dumps({
        "primitives": ANI_DATA["primitives"],
        "patterns": ANI_DATA["patterns"]
    }, indent=2), encoding="utf-8")
    (API_DIR / "archetypes.json").write_text(json.dumps(ANI_DATA["archetypes"], indent=2), encoding="utf-8")
    print(f"    - public/api/data.json")
    print(f"    - public/api/primitives.json")
    print(f"    - public/api/archetypes.json")

    # 3. Security headers & Manifest
    headers_content = """/*
  X-Frame-Options: DENY
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: document-domain=(), geolocation=(), camera=(), microphone=()
  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'
  Cache-Control: public, max-age=3600
"""
    (PUBLIC_DIR / "_headers").write_text(headers_content.strip() + "\\n", encoding="utf-8")

    manifest = {
        "name": "HUMMBL ANI",
        "short_name": "ANI",
        "description": "Artificial Narrow Intelligence Taxonomy & System Design",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#0b0f17",
        "theme_color": "#12633c"
    }
    (PUBLIC_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"    - public/_headers and public/manifest.json")
    print("[+] hummbl-ani build complete.")

if __name__ == "__main__":
    build()
