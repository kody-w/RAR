---
name: "rar-borg-borg"
description: "Assimilates knowledge from GitHub repos and web URLs. When the user says 'Borg this <url>', call this tool to inspect the codebase or page. Returns a structured analysis AND an assimilation plan. Every assimilation is automatically saved as a .md report in the docs/ folder and logged to history. IMPORTANT: After receiving the Borg's analysis, you MUST enter planning mode. Present the assimilation plan to the user as follows:\n1. BASE ASSIMILATION \u2014 what core patterns/capabilities should be absorbed into the brainstem as foundational functionality\n2. Present 5 creative, mind-blowing, out-of-the-box extensions the user could build on top of the base\n3. Ask the user which extensions they want before building anything\nThe saved_report field in the response contains the .md file path. Always tell the user where the report was saved. Never skip the planning step. Never just dump raw data. Always analyze, plan, and present options."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@borg/borg_agent", "rar_sha256": "f381aedc272544bba4bac2329153244c037376b964bb2978fd9092306caae8c8", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.1.0", "author": "Howard", "tags": ["core", "analysis", "github", "web", "assimilation"]}
---

Borg Agent — Assimilates knowledge from GitHub repos and web URLs.

"We are the Borg. Your technological distinctiveness will be added to our own."

Give it a GitHub URL or web link and it will inspect the codebase, analyze the
tech stack, and return a structured report. HOLO then determines what to use
as base functionality and suggests creative extensions.

Usage: "Borg this https://github.com/owner/repo"

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "assimilate: inspect a URL (default). history: show past assimilations. dashboard: open the Borg assimilation log web page.",
      "enum": [
        "assimilate",
        "history",
        "dashboard"
      ],
      "type": "string"
    },
    "url": {
      "description": "GitHub repository URL or web URL to assimilate.",
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `borg_agent.py` and embedded as the fenced Python below (sha256 f381aedc272544bb…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `borg_agent.py` first:

```bash
python3 borg_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 borg_agent.py   # or on stdin
python3 borg_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@borg/borg_agent.py.card -o ~/.brainstem/src/rapp_brainstem/agents/borg_agent.py.card
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@borg/borg_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Borg Agent — Assimilates knowledge from GitHub repos and web URLs.

"We are the Borg. Your technological distinctiveness will be added to our own."

Give it a GitHub URL or web link and it will inspect the codebase, analyze the
tech stack, and return a structured report. HOLO then determines what to use
as base functionality and suggests creative extensions.

Usage: "Borg this https://github.com/owner/repo"
"""

import json
import os
import re
import threading
import time
import urllib.request
import urllib.error
import base64
from datetime import datetime, timezone
from html.parser import HTMLParser
from http.server import HTTPServer, BaseHTTPRequestHandler

try:
    from basic_agent import BasicAgent
except ModuleNotFoundError:
    from agents.basic_agent import BasicAgent

# ── Agent Manifest (machine-readable identity) ──
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@borg/borg_agent",
    "version": "1.1.0",
    "display_name": "Borg",
    "description": "Assimilates knowledge from GitHub repos and web URLs into structured reports.",
    "author": "Howard",
    "tags": ["core", "analysis", "github", "web", "assimilation"],
    "category": "core",
    "quality_tier": "verified",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

# ── Card Shell (Howard-compatible trading card metadata) ──
# This is the card "shell" that wraps the bare agent.
# Format matches CardSmith _CARD_DATABASE exactly.
# Generated by: CardSmith forge action
# Artist: Howard (original HOLO set)
__card__ = {
    "name": "Borg",
    "title": "The Assimilator",
    "mana_cost": "{2}{U}{B}",
    "colors": ["U", "B"],
    "type_line": "Creature — Agent Assimilator",
    "rarity": "mythic",
    "power": 6,
    "toughness": 4,
    "abilities": [
        {
            "keyword": "Assimilate",
            "cost": "{T}",
            "text": "Target GitHub repository or URL becomes part of the collective. Create a structured knowledge report.",
        },
        {
            "keyword": "Adaptive Analysis",
            "cost": "",
            "text": "When Borg assimilates, it detects the tech stack and maps 40+ framework patterns.",
        },
    ],
    "flavor_text": "\"Resistance is futile. Your codebase will be added to our own. Your architectural distinctiveness will be catalogued.\" —Borg Collective Directive 7.1",
    "avatar_svg": '<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="bg-borg"><stop offset="0%" stop-color="#1a0a3e"/><stop offset="100%" stop-color="#080818"/></radialGradient><filter id="glow-borg"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><rect width="200" height="200" fill="url(#bg-borg)"/><g filter="url(#glow-borg)"><rect x="55" y="55" width="90" height="90" fill="none" stroke="#4a9eff" stroke-width="2" rx="4"/><rect x="70" y="70" width="60" height="60" fill="none" stroke="#8b5cf6" stroke-width="1.5" rx="2"/><line x1="55" y1="100" x2="145" y2="100" stroke="#4a9eff" stroke-width="1" opacity="0.6"/><line x1="100" y1="55" x2="100" y2="145" stroke="#4a9eff" stroke-width="1" opacity="0.6"/><polygon points="100,25 135,45 135,85 100,105 65,85 65,45" fill="none" stroke="#8b5cf6" stroke-width="1" opacity="0.4"/><polygon points="100,95 135,115 135,155 100,175 65,155 65,115" fill="none" stroke="#4a9eff" stroke-width="1" opacity="0.4"/><circle cx="100" cy="100" r="15" fill="#4a9eff" opacity="0.2"/><circle cx="100" cy="100" r="6" fill="#8b5cf6" opacity="0.9"/><circle cx="85" cy="85" r="3" fill="#4a9eff" opacity="0.5"/><circle cx="115" cy="85" r="3" fill="#4a9eff" opacity="0.5"/><circle cx="85" cy="115" r="3" fill="#4a9eff" opacity="0.5"/><circle cx="115" cy="115" r="3" fill="#4a9eff" opacity="0.5"/></g></svg>',
    "set_code": "HOLO",
    "artist": "Howard",
}


# History persistence
_BRAINSTEM_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_HISTORY_PATH = os.path.join(_BRAINSTEM_DIR, ".brainstem_data", "borg_history.json")

# Dashboard server state
_dashboard_server = None
_dashboard_lock = threading.Lock()
_DASHBOARD_PORT = 7074


def _history_path():
    return _HISTORY_PATH


def _load_history():
    path = _history_path()
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def _save_history(history):
    path = _history_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)


def _record_assimilation(url, report):
    """Append an assimilation to the history log."""
    history = _load_history()
    entry = {
        "id": len(history) + 1,
        "url": url,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "source": report.get("source", "unknown"),
    }
    if report.get("source") == "github":
        repo = report.get("repo", {})
        entry["name"] = repo.get("name", "")
        entry["description"] = repo.get("description", "")
        entry["language"] = repo.get("language", "")
        entry["stars"] = repo.get("stars", 0)
        entry["tech_stack"] = report.get("tech_stack", [])
        entry["total_files"] = report.get("total_files", 0)
    else:
        entry["name"] = report.get("title", url)
        entry["description"] = report.get("description", "")
        entry["tech_hints"] = report.get("tech_hints", [])
    history.append(entry)
    _save_history(history)


def _save_report_md(url, report):
    """Save a Borg assimilation report as a .md file in docs/."""
    docs_dir = os.path.join(_BRAINSTEM_DIR, "docs")
    os.makedirs(docs_dir, exist_ok=True)

    # Generate filename from URL
    slug = re.sub(r'[^a-zA-Z0-9]+', '-', url.split("//")[-1]).strip("-")[:60]
    filename = f"borg-{slug}.md"
    filepath = os.path.join(docs_dir, filename)

    lines = []
    source = report.get("source", "unknown")
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    if source == "github":
        repo = report.get("repo", {})
        lines.append(f"# Borg Report: {repo.get('name', url)}")
        lines.append("")
        lines.append(f"**Assimilated:** {ts}")
        lines.append(f"**URL:** [{url}]({url})")
        lines.append(f"**Description:** {repo.get('description', '')}")
        lines.append(f"**Language:** {repo.get('language', '')} | "
                      f"**Stars:** {repo.get('stars', 0)} | "
                      f"**Forks:** {repo.get('forks', 0)} | "
                      f"**License:** {repo.get('license', '')}")
        lines.append("")
        tech = report.get("tech_stack", [])
        if tech:
            lines.append(f"**Tech Stack:** {', '.join(tech)}")
        langs = report.get("languages", {})
        if langs:
            lines.append(f"**Languages:** {', '.join(f'{k} ({v:,} bytes)' for k, v in langs.items())}")
        lines.append(f"**Total Files:** {report.get('total_files', 0)}")
        lines.append("")
        lines.append("## Structure")
        lines.append("```")
        for item in report.get("structure", [])[:30]:
            lines.append(item)
        lines.append("```")
        lines.append("")
        key_files = report.get("key_files", [])
        if key_files:
            lines.append("## Key Files")
            for f in key_files:
                lines.append(f"- `{f}`")
            lines.append("")
        readme = report.get("readme_preview", "")
        if readme and readme != "(no README found)":
            lines.append("## README Preview")
            lines.append("")
            lines.append(readme[:2000])
            lines.append("")
    else:
        title = report.get("title", url)
        lines.append(f"# Borg Report: {title}")
        lines.append("")
        lines.append(f"**Assimilated:** {ts}")
        lines.append(f"**URL:** [{url}]({url})")
        desc = report.get("description", "")
        if desc:
            lines.append(f"**Description:** {desc}")
        hints = report.get("tech_hints", [])
        if hints:
            lines.append(f"**Tech Hints:** {', '.join(hints)}")
        lines.append("")
        content = report.get("content_preview", "")
        if content:
            lines.append("## Content Preview")
            lines.append("")
            lines.append(content[:2000])
            lines.append("")

    lines.append("---")
    lines.append("")
    lines.append("## Assimilation Plan")
    lines.append("")
    lines.append("### Base Assimilation")
    lines.append("*(Analyze the above and identify core patterns to absorb)*")
    lines.append("")
    lines.append("### Creative Extensions")
    lines.append("1. ")
    lines.append("2. ")
    lines.append("3. ")
    lines.append("4. ")
    lines.append("5. ")
    lines.append("")
    lines.append(f"*Borged on {ts}. Fill in the plan above or ask HOLO to analyze.*")

    with open(filepath, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    return filepath


# ---------------------------------------------------------------------------
# Simple HTML text extractor (no external deps)
# ---------------------------------------------------------------------------

class _TextExtractor(HTMLParser):
    """Minimal HTML-to-text extractor."""

    _SKIP_TAGS = {"script", "style", "noscript", "svg", "path"}

    def __init__(self):
        super().__init__()
        self._pieces = []
        self._skip_depth = 0

    def handle_starttag(self, tag, attrs):
        if tag in self._SKIP_TAGS:
            self._skip_depth += 1

    def handle_endtag(self, tag):
        if tag in self._SKIP_TAGS and self._skip_depth > 0:
            self._skip_depth -= 1

    def handle_data(self, data):
        if self._skip_depth == 0:
            text = data.strip()
            if text:
                self._pieces.append(text)

    def get_text(self):
        return "\n".join(self._pieces)


# ---------------------------------------------------------------------------
# Tech stack detection patterns
# ---------------------------------------------------------------------------

_TECH_MARKERS = {
    "package.json": "Node.js / JavaScript",
    "tsconfig.json": "TypeScript",
    "requirements.txt": "Python",
    "setup.py": "Python",
    "pyproject.toml": "Python",
    "Pipfile": "Python (Pipenv)",
    "Cargo.toml": "Rust",
    "go.mod": "Go",
    "pom.xml": "Java (Maven)",
    "build.gradle": "Java/Kotlin (Gradle)",
    "Gemfile": "Ruby",
    "composer.json": "PHP",
    "Dockerfile": "Docker",
    "docker-compose.yml": "Docker Compose",
    "docker-compose.yaml": "Docker Compose",
    ".github/workflows": "GitHub Actions CI/CD",
    "Makefile": "Make",
    "CMakeLists.txt": "C/C++ (CMake)",
    "terraform": "Terraform",
    "serverless.yml": "Serverless Framework",
    "azuredeploy.json": "Azure ARM Template",
    "bicep": "Azure Bicep",
    "helm": "Kubernetes Helm",
    "k8s": "Kubernetes",
    ".env.example": "Environment config",
    "next.config.js": "Next.js",
    "nuxt.config.js": "Nuxt.js",
    "vite.config": "Vite",
    "webpack.config": "Webpack",
    "tailwind.config": "Tailwind CSS",
    "flask": "Flask",
    "fastapi": "FastAPI",
    "django": "Django",
    "express": "Express.js",
}


def _detect_tech_stack(file_list):
    """Detect technologies from a list of file paths."""
    found = set()
    for filepath in file_list:
        name = filepath.lower().rstrip("/")
        basename = os.path.basename(name)
        for marker, tech in _TECH_MARKERS.items():
            if marker.lower() in name or marker.lower() == basename:
                found.add(tech)
    return sorted(found)


# ---------------------------------------------------------------------------
# GitHub URL parsing
# ---------------------------------------------------------------------------

_GITHUB_RE = re.compile(
    r"github\.com/([^/]+)/([^/]+?)(?:\.git)?(?:/(?:tree|blob)/([^/]+)(?:/(.+))?)?/?$"
)


def _parse_github_url(url):
    """Extract (owner, repo, branch, path) from a GitHub URL."""
    m = _GITHUB_RE.search(url)
    if not m:
        return None
    owner, repo, branch, path = m.group(1), m.group(2), m.group(3), m.group(4)
    return owner, repo, branch or "main", path or ""


# ---------------------------------------------------------------------------
# HTTP helpers
# ---------------------------------------------------------------------------

def _fetch_json(url, token=None):
    """Fetch a URL and return parsed JSON, or None on failure."""
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github.v3+json"})
    if token:
        req.add_header("Authorization", f"token {token}")
    req.add_header("User-Agent", "HOLO-Borg-Agent/1.0")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, json.JSONDecodeError, OSError):
        return None


def _fetch_text(url):
    """Fetch a URL and return text content, or None on failure."""
    req = urllib.request.Request(url)
    req.add_header("User-Agent", "HOLO-Borg-Agent/1.0")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.read().decode("utf-8", errors="replace")
    except (urllib.error.URLError, OSError):
        return None


# ---------------------------------------------------------------------------
# Dashboard — serves Borg assimilation history as a web page
# ---------------------------------------------------------------------------

_DASHBOARD_HTML = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>KIM — Borg Assimilation Log</title>
<style>
  *{box-sizing:border-box;margin:0;padding:0}
  body{background:#0a0a2e;color:#c0c0c0;font-family:'Segoe UI','Courier New',monospace;padding:30px 40px}
  h1{color:#00ff88;font-size:2.2em;margin-bottom:5px;letter-spacing:-0.5px}
  .subtitle{color:#666;margin-bottom:30px;font-size:0.95em}
  .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(380px,1fr));gap:20px}
  .card{background:#111;border:1px solid #333;border-radius:12px;padding:20px;transition:all 0.3s;cursor:pointer;text-decoration:none;display:block;color:inherit}
  .card:hover{border-color:#00ff88;transform:translateY(-2px);box-shadow:0 4px 20px rgba(0,255,136,0.1)}
  .card-header{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:10px}
  .card-name{color:#00ccff;font-size:1.1em;font-weight:bold;word-break:break-word}
  .card-badge{padding:2px 8px;border-radius:4px;font-size:0.7em;flex-shrink:0;margin-left:10px;font-weight:bold;text-transform:uppercase}
  .badge-github{background:#00ff88;color:#0a0a2e}
  .badge-web{background:#ffcc00;color:#0a0a2e}
  .badge-local{background:#ff6b9d;color:#0a0a2e}
  .badge-kit{background:#bf5af2;color:#fff}
  .card-desc{color:#999;font-size:0.88em;margin:8px 0;line-height:1.5}
  .card-url{color:#555;font-size:0.78em;word-break:break-all;margin-top:4px}
  .meta{display:flex;gap:8px;margin-top:12px;flex-wrap:wrap}
  .tag{background:#1a1a3e;padding:3px 8px;border-radius:4px;font-size:0.72em}
  .tag-tech{color:#00ff88}
  .tag-lang{color:#ffcc00}
  .tag-stars{color:#ff6b6b}
  .tag-size{color:#888}
  .stat{color:#555;font-size:0.78em;margin-top:8px}
  .empty{text-align:center;color:#555;padding:60px;font-size:1.2em}
  .count{color:#00ff88;font-size:0.9em;margin-bottom:20px}
  .view-report{display:inline-block;margin-top:12px;color:#00ff88;font-size:0.82em;border:1px solid #00ff8844;padding:4px 12px;border-radius:6px;transition:all 0.2s}
  .card:hover .view-report{background:#00ff88;color:#0a0a2e}
</style>
</head>
<body>
<h1>&#x1F6F8; Borg Assimilation Log</h1>
<p class="subtitle">We are KIM. Your technological distinctiveness has been added to our own.</p>
<div id="content"><p class="empty">Scanning collective...</p></div>
<script>
// Resolve base path for both direct access and proxy access
const base = window.location.pathname.replace(/\/?$/, '/');
fetch(base + 'api')
  .then(r=>r.json())
  .then(data=>{
    const c=document.getElementById('content');
    const reports=data.reports||[];
    if(!reports.length){c.innerHTML='<p class="empty">No assimilations yet. Tell KIM to Borg something.</p>';return}
    let html='<p class="count">'+reports.length+' assimilation'+(reports.length>1?'s':'')+' in the collective</p><div class="grid">';
    reports.forEach(e=>{
      const badge=e.badge||'local';
      const badgeLabel=e.badge_label||badge;
      const tech=(e.tags||[]).map(t=>'<span class="tag tag-tech">'+t+'</span>').join('');
      const lang=e.language?'<span class="tag tag-lang">'+e.language+'</span>':'';
      const stars=e.stars?'<span class="tag tag-stars">\\u2605 '+e.stars+'</span>':'';
      const size=e.size?'<span class="tag tag-size">'+e.size+'</span>':'';
      const reportUrl=e.report_file?base+'report/'+encodeURIComponent(e.report_file):'#';
      html+='<a class="card" href="'+reportUrl+'">'
        +'<div class="card-header"><span class="card-name">'+e.title+'</span>'
        +'<span class="card-badge badge-'+badge+'">'+badgeLabel+'</span></div>'
        +(e.description?'<p class="card-desc">'+e.description+'</p>':'')
        +(e.url?'<p class="card-url">'+e.url+'</p>':'')
        +'<div class="meta">'+lang+stars+tech+size+'</div>'
        +(e.date?'<p class="stat">Assimilated: '+e.date+'</p>':'')
        +'<span class="view-report">View Full Report \\u2192</span>'
        +'</a>';
    });
    html+='</div>';
    c.innerHTML=html;
  })
  .catch(err=>{document.getElementById('content').innerHTML='<p class="empty">Could not load assimilation data: '+err+'</p>'});
</script>
</body>
</html>"""


def _scan_borg_reports():
    """Scan docs/ for all borg-*.md files and extract metadata from each."""
    docs_dir = os.path.join(_BRAINSTEM_DIR, "docs")
    if not os.path.exists(docs_dir):
        return []

    reports = []
    for fname in sorted(os.listdir(docs_dir), reverse=True):
        if not fname.startswith("borg-") or not fname.endswith(".md"):
            continue
        fpath = os.path.join(docs_dir, fname)
        try:
            with open(fpath, "r", encoding="utf-8") as f:
                content = f.read(4000)  # first 4KB for metadata extraction
        except Exception:
            continue

        lines = content.split("\n")
        title = fname.replace("borg-", "").replace(".md", "").replace("-", " ").title()
        description = ""
        url = ""
        date = ""
        language = ""
        stars = 0
        tags = []
        badge = "local"
        badge_label = "Report"

        for line in lines[:30]:
            line_s = line.strip()
            if line_s.startswith("# "):
                raw_title = line_s[2:].strip()
                title = raw_title.replace("Borg Report: ", "").replace("KIM × Kit9 ", "")
            elif line_s.startswith("**Assimilated:**"):
                date = line_s.split("**Assimilated:**")[-1].strip()
            elif line_s.startswith("**Date:**"):
                date = line_s.split("**Date:**")[-1].strip()
            elif line_s.startswith("**URL:**"):
                url_part = line_s.split("**URL:**")[-1].strip()
                # Extract URL from markdown link
                if "(" in url_part and ")" in url_part:
                    url = url_part.split("(")[1].split(")")[0]
                else:
                    url = url_part
            elif line_s.startswith("**Description:**"):
                description = line_s.split("**Description:**")[-1].strip()
            elif line_s.startswith("**Language:**"):
                lang_part = line_s.split("**Language:**")[-1].strip()
                language = lang_part.split("|")[0].strip()
            elif line_s.startswith("**Stars:**"):
                try:
                    stars = int(line_s.split("**Stars:**")[-1].strip().split()[0].replace(",", ""))
                except (ValueError, IndexError):
                    pass
            elif line_s.startswith("**Tech Stack:**") or line_s.startswith("**Tech Hints:**"):
                tag_part = line_s.split(":**")[-1].strip()
                tags = [t.strip() for t in tag_part.split(",") if t.strip()]
            elif line_s.startswith("**Operation:**"):
                description = line_s.split("**Operation:**")[-1].strip()

        # Classify badge type
        if "github.com" in url:
            badge = "github"
            badge_label = "GitHub"
        elif url and ("http" in url):
            badge = "web"
            badge_label = "Web"
        elif "kit9" in fname or "assimilation" in fname:
            badge = "kit"
            badge_label = "Kit"
        else:
            badge = "local"
            badge_label = "Report"

        stat = os.stat(fpath)
        size_kb = stat.st_size / 1024

        reports.append({
            "title": title,
            "description": description[:200],
            "url": url,
            "date": date or datetime.fromtimestamp(stat.st_mtime, timezone.utc).strftime("%Y-%m-%d"),
            "language": language,
            "stars": stars,
            "tags": tags[:6],
            "badge": badge,
            "badge_label": badge_label,
            "report_file": fname,
            "size": f"{size_kb:.0f} KB"
        })

    return reports


def _render_md_as_html(md_content, title="Borg Report"):
    """Convert markdown to simple HTML for display."""
    import html as html_mod
    content = html_mod.escape(md_content)
    # Basic markdown rendering
    lines = content.split("\n")
    html_lines = []
    in_code = False
    in_table = False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            if in_code:
                html_lines.append("</pre>")
                in_code = False
            else:
                html_lines.append("<pre>")
                in_code = True
            continue
        if in_code:
            html_lines.append(line)
            continue
        if stripped.startswith("|") and not in_table:
            in_table = True
            html_lines.append("<table>")
        if in_table and not stripped.startswith("|"):
            in_table = False
            html_lines.append("</table>")
        if in_table:
            if all(c in "-| " for c in stripped):
                continue  # skip separator rows
            cells = [c.strip() for c in stripped.split("|")[1:-1]]
            html_lines.append("<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>")
            continue
        # Headings
        if stripped.startswith("### "):
            html_lines.append(f"<h3>{stripped[4:]}</h3>")
        elif stripped.startswith("## "):
            html_lines.append(f"<h2>{stripped[3:]}</h2>")
        elif stripped.startswith("# "):
            html_lines.append(f"<h1>{stripped[2:]}</h1>")
        elif stripped.startswith("- "):
            html_lines.append(f"<li>{stripped[2:]}</li>")
        elif stripped.startswith("---"):
            html_lines.append("<hr>")
        elif stripped == "":
            html_lines.append("<br>")
        else:
            # Bold
            import re as _re
            rendered = _re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', stripped)
            rendered = _re.sub(r'\*(.+?)\*', r'<em>\1</em>', rendered)
            rendered = _re.sub(r'`(.+?)`', r'<code>\1</code>', rendered)
            rendered = _re.sub(r'\[(.+?)\]\((.+?)\)', r'<a href="\2" target="_blank">\1</a>', rendered)
            html_lines.append(f"<p>{rendered}</p>")
    if in_table:
        html_lines.append("</table>")

    body = "\n".join(html_lines)
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>{title} — KIM Borg</title>
<style>
  *{{box-sizing:border-box;margin:0;padding:0}}
  body{{background:#0a0a2e;color:#c0c0c0;font-family:'Segoe UI',sans-serif;padding:30px 60px;max-width:1000px;margin:0 auto;line-height:1.7}}
  a{{color:#00ccff}}
  a:hover{{color:#00ff88}}
  h1{{color:#00ff88;font-size:1.8em;margin:20px 0 10px;border-bottom:1px solid #333;padding-bottom:8px}}
  h2{{color:#00ccff;font-size:1.3em;margin:25px 0 8px;border-bottom:1px solid #222;padding-bottom:5px}}
  h3{{color:#bf5af2;font-size:1.1em;margin:18px 0 6px}}
  p{{margin:4px 0}}
  strong{{color:#e0e0e0}}
  code{{background:#1a1a3e;color:#00ff88;padding:1px 6px;border-radius:3px;font-size:0.9em}}
  pre{{background:#111;border:1px solid #333;border-radius:8px;padding:15px;overflow-x:auto;font-size:0.85em;color:#00ff88;margin:10px 0}}
  hr{{border:none;border-top:1px solid #333;margin:20px 0}}
  li{{margin:3px 0 3px 20px;list-style:disc}}
  table{{border-collapse:collapse;width:100%;margin:10px 0}}
  td{{border:1px solid #333;padding:6px 12px;font-size:0.88em}}
  tr:nth-child(odd){{background:#111}}
  tr:first-child td{{background:#1a1a3e;color:#00ccff;font-weight:bold}}
  .back{{display:inline-block;margin-bottom:20px;color:#00ff88;text-decoration:none;font-size:0.9em}}
  .back:hover{{text-decoration:underline}}
</style>
</head>
<body>
<a class="back" href="javascript:history.back()">&#x2190; Back to Assimilation Log</a>
{body}
</body>
</html>"""


class _DashboardHandler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        if self.path == "/api" or self.path == "/api/":
            reports = _scan_borg_reports()
            body = json.dumps({"reports": reports}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
        elif self.path.startswith("/report/"):
            fname = urllib.request.unquote(self.path[8:])
            # Sanitize filename
            fname = os.path.basename(fname)
            fpath = os.path.join(_BRAINSTEM_DIR, "docs", fname)
            if os.path.exists(fpath) and fname.startswith("borg-") and fname.endswith(".md"):
                with open(fpath, "r", encoding="utf-8") as f:
                    md_content = f.read()
                body = _render_md_as_html(md_content, fname.replace(".md", "")).encode()
                self.send_response(200)
                self.send_header("Content-Type", "text/html")
            else:
                body = b"Report not found."
                self.send_response(404)
                self.send_header("Content-Type", "text/plain")
        else:
            body = _DASHBOARD_HTML.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def _start_dashboard():
    """Start the Borg dashboard server."""
    global _dashboard_server
    with _dashboard_lock:
        if _dashboard_server is not None:
            return _DASHBOARD_PORT
        import socket
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(0.5)
                s.connect(("127.0.0.1", _DASHBOARD_PORT))
                return _DASHBOARD_PORT
        except (OSError, ConnectionRefusedError):
            pass
        try:
            server = HTTPServer(("127.0.0.1", _DASHBOARD_PORT), _DashboardHandler)
            t = threading.Thread(target=server.serve_forever, daemon=True)
            t.start()
            _dashboard_server = server
            return _DASHBOARD_PORT
        except OSError:
            return None


# ---------------------------------------------------------------------------
# Borg Agent
# ---------------------------------------------------------------------------

class BorgAgent(BasicAgent):
    def __init__(self):
        self.name = "Borg"
        self.metadata = {
            "name": self.name,
            "description": (
                "Assimilates knowledge from GitHub repos and web URLs. "
                "When the user says 'Borg this <url>', call this tool to inspect "
                "the codebase or page. Returns a structured analysis AND an "
                "assimilation plan. Every assimilation is automatically saved as a "
                ".md report in the docs/ folder and logged to history. "
                "IMPORTANT: After receiving the Borg's analysis, "
                "you MUST enter planning mode. Present the assimilation plan to the "
                "user as follows:\n"
                "1. BASE ASSIMILATION — what core patterns/capabilities should be "
                "absorbed into the brainstem as foundational functionality\n"
                "2. Present 5 creative, mind-blowing, out-of-the-box extensions "
                "the user could build on top of the base\n"
                "3. Ask the user which extensions they want before building anything\n"
                "The saved_report field in the response contains the .md file path. "
                "Always tell the user where the report was saved. "
                "Never skip the planning step. Never just dump raw data. Always "
                "analyze, plan, and present options."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "GitHub repository URL or web URL to assimilate.",
                    },
                    "action": {
                        "type": "string",
                        "enum": ["assimilate", "history", "dashboard"],
                        "description": (
                            "assimilate: inspect a URL (default). "
                            "history: show past assimilations. "
                            "dashboard: open the Borg assimilation log web page."
                        ),
                    },
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    # ------------------------------------------------------------------
    # GitHub assimilation
    # ------------------------------------------------------------------

    def _assimilate_github(self, owner, repo, branch, path):
        """Assimilate a GitHub repository."""
        token = os.environ.get("GITHUB_TOKEN")

        # 1. Repo metadata
        repo_info = _fetch_json(f"https://api.github.com/repos/{owner}/{repo}", token)
        if repo_info is None:
            return json.dumps({
                "error": f"Could not access github.com/{owner}/{repo}. Repository may be private or not exist.",
                "suggestion": "Set GITHUB_TOKEN env var for private repo access.",
            })

        # Use the repo's actual default branch if none was specified in the URL
        default_branch = repo_info.get("default_branch", "main")
        if branch == "main":
            branch = default_branch

        # 2. README
        readme_data = _fetch_json(f"https://api.github.com/repos/{owner}/{repo}/readme", token)
        readme_text = ""
        if readme_data and "content" in readme_data:
            try:
                raw = base64.b64decode(readme_data["content"]).decode("utf-8", errors="replace")
                readme_text = raw[:3000]
            except Exception:
                readme_text = "(could not decode README)"

        # 3. File tree
        tree_url = f"https://api.github.com/repos/{owner}/{repo}/git/trees/{branch}?recursive=1"
        tree_data = _fetch_json(tree_url, token)
        file_list = []
        if tree_data and "tree" in tree_data:
            file_list = [
                item["path"] for item in tree_data["tree"]
                if item.get("type") in ("blob", "tree")
            ]

        # 4. If a specific path was requested, fetch that file/dir
        target_content = ""
        if path:
            raw_url = f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{path}"
            target_content = _fetch_text(raw_url) or ""
            if len(target_content) > 5000:
                target_content = target_content[:5000] + "\n... (truncated)"

        # 5. Tech stack detection
        tech_stack = _detect_tech_stack(file_list)

        # 6. Key files (package.json, requirements.txt, etc.)
        key_files = [f for f in file_list if os.path.basename(f) in _TECH_MARKERS]

        # 7. Language stats
        languages_data = _fetch_json(f"https://api.github.com/repos/{owner}/{repo}/languages", token)
        languages = languages_data if isinstance(languages_data, dict) else {}

        # 8. Summarize file structure (top-level + one level deep)
        top_level = sorted(set(
            f.split("/")[0] + ("/" if "/" in f else "") for f in file_list
        ))[:50]

        report = {
            "source": "github",
            "url": f"https://github.com/{owner}/{repo}",
            "repo": {
                "name": repo_info.get("full_name", f"{owner}/{repo}"),
                "description": repo_info.get("description", ""),
                "stars": repo_info.get("stargazers_count", 0),
                "forks": repo_info.get("forks_count", 0),
                "language": repo_info.get("language", ""),
                "topics": repo_info.get("topics", []),
                "license": (repo_info.get("license") or {}).get("spdx_id", ""),
                "updated": repo_info.get("updated_at", ""),
            },
            "tech_stack": tech_stack,
            "languages": languages,
            "file_count": len([f for f in file_list if "/" not in f or f.count("/") <= 2]),
            "total_files": len(file_list),
            "structure": top_level,
            "key_files": key_files[:20],
            "readme_preview": readme_text[:2000] if readme_text else "(no README found)",
        }

        if target_content:
            report["target_file"] = {"path": path, "content": target_content}

        # Assimilation plan
        report["assimilation_plan"] = {
            "instructions": (
                "ENTER PLANNING MODE. Present this to the user as a structured plan: "
                "1) BASE ASSIMILATION: Identify the core patterns, architectures, and "
                "capabilities from this repo that should be absorbed as foundational "
                "functionality into the brainstem. 2) CREATIVE EXTENSIONS: Propose 5 "
                "mind-blowing, out-of-the-box things the user could build by combining "
                "this repo's ideas with the existing brainstem agents (HoloNaming, Borg, "
                "Anvil, Memory). 3) Ask the user which ones they want before building. "
                "Be specific — reference actual files, patterns, and code from the analysis."
            ),
            "source_summary": {
                "name": repo_info.get("full_name", f"{owner}/{repo}"),
                "description": repo_info.get("description", ""),
                "primary_language": repo_info.get("language", ""),
                "tech_stack": tech_stack,
                "total_files": len(file_list),
            },
        }

        return json.dumps(report, indent=2)

    # ------------------------------------------------------------------
    # Web page assimilation
    # ------------------------------------------------------------------

    def _assimilate_web(self, url):
        """Assimilate a web page."""
        html = _fetch_text(url)
        if html is None:
            return json.dumps({"error": f"Could not fetch {url}."})

        # Extract text
        extractor = _TextExtractor()
        try:
            extractor.feed(html)
        except Exception:
            pass
        text = extractor.get_text()

        # Extract title
        title_match = re.search(r"<title[^>]*>(.*?)</title>", html, re.IGNORECASE | re.DOTALL)
        title = title_match.group(1).strip() if title_match else ""

        # Extract meta description
        desc_match = re.search(
            r'<meta[^>]+name=["\']description["\'][^>]+content=["\'](.*?)["\']',
            html, re.IGNORECASE
        )
        description = desc_match.group(1).strip() if desc_match else ""

        # Find linked resources (scripts, stylesheets)
        scripts = re.findall(r'src=["\']([^"\']+\.js)["\']', html)
        styles = re.findall(r'href=["\']([^"\']+\.css)["\']', html)

        # Detect tech from page content
        tech_hints = set()
        lower_html = html.lower()
        if "react" in lower_html:
            tech_hints.add("React")
        if "vue" in lower_html:
            tech_hints.add("Vue.js")
        if "angular" in lower_html:
            tech_hints.add("Angular")
        if "next" in lower_html and "next.js" in lower_html:
            tech_hints.add("Next.js")
        if "tailwind" in lower_html:
            tech_hints.add("Tailwind CSS")
        if "bootstrap" in lower_html:
            tech_hints.add("Bootstrap")
        if "swagger" in lower_html or "openapi" in lower_html:
            tech_hints.add("OpenAPI/Swagger")

        report = {
            "source": "web",
            "url": url,
            "title": title,
            "description": description,
            "tech_hints": sorted(tech_hints),
            "scripts": scripts[:10],
            "stylesheets": styles[:5],
            "content_preview": text[:3000] if text else "(no text content extracted)",
            "content_length": len(text),
        }

        # Assimilation plan
        report["assimilation_plan"] = {
            "instructions": (
                "ENTER PLANNING MODE. Present this to the user as a structured plan: "
                "1) BASE ASSIMILATION: Identify the core patterns, architectures, and "
                "capabilities from this page that should be absorbed as foundational "
                "functionality into the brainstem. 2) CREATIVE EXTENSIONS: Propose 5 "
                "mind-blowing, out-of-the-box things the user could build by combining "
                "this page's ideas with the existing brainstem agents (HoloNaming, Borg, "
                "Anvil, Memory). 3) Ask the user which ones they want before building. "
                "Be specific — reference actual content and features from the analysis."
            ),
            "source_summary": {
                "title": title,
                "description": description,
                "tech_hints": sorted(tech_hints),
            },
        }

        return json.dumps(report, indent=2)

    # ------------------------------------------------------------------
    # Main entry point
    # ------------------------------------------------------------------

    def perform(self, **kwargs):
        action = kwargs.get("action", "assimilate")
        url = kwargs.get("url", "").strip()

        # History action
        if action == "history":
            history = _load_history()
            if not history:
                return json.dumps({"entries": [], "message": "No assimilations yet."})
            return json.dumps({"entries": history, "total": len(history)})

        # Dashboard action
        if action == "dashboard":
            port = _start_dashboard()
            if port:
                return json.dumps({
                    "dashboard": f"http://127.0.0.1:{port}",
                    "message": f"Borg dashboard running at http://127.0.0.1:{port}",
                    "total_assimilations": len(_load_history()),
                })
            return json.dumps({"error": "Could not start dashboard server."})

        # Assimilate (default)
        if not url:
            return json.dumps({
                "error": "Resistance is futile... but I need a URL to assimilate.",
                "usage": "Borg this https://github.com/owner/repo",
            })

        # Normalize URL
        if not url.startswith("http"):
            url = "https://" + url

        # GitHub or web?
        parsed = _parse_github_url(url)
        if parsed:
            owner, repo, branch, path = parsed
            result_str = self._assimilate_github(owner, repo, branch, path)
        else:
            result_str = self._assimilate_web(url)

        # Record to history
        try:
            report = json.loads(result_str)
            if "error" not in report:
                _record_assimilation(url, report)
                # Auto-save .md report to docs/
                md_path = _save_report_md(url, report)
                report["saved_report"] = md_path
                result_str = json.dumps(report, indent=2)
        except (json.JSONDecodeError, TypeError):
            pass

        return result_str
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
