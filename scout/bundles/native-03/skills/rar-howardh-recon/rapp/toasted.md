---
name: "rar-howardh-recon"
description: "URL intelligence scanner. Point it at any URL to get a full recon report: tech stack, security headers, API schema, performance, SSL, redirects. Every scan produces an HTML report that auto-opens. action=scan for full recon, action=api for API focus, action=security for security audit, action=compare for side-by-side, action=history for past scans."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@howardh/recon_agent", "rar_sha256": "3d26f7412310635f9b35e26a324ecfdb1af86ea26b0069e753d95a76d4c9d089", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Howard Hoy", "tags": ["recon", "url", "security", "api", "scanner", "headers", "ssl", "tech-stack"]}
---

Recon — "Every URL has a story. I read it first." — Made by HOLO

URL intelligence scanner. Point it at any URL and get a full recon report:tech stack, security
headers, API schema, performance, SSL certificate, redirects. Every scan
produces a self-contained HTML report that auto-opens in your browser.

## 5 Usage Examples

1. "Recon https://api.github.com"
   → Recon action=scan, url="https://api.github.com"
   → Full scan: headers, tech stack, security, performance, SSL

2. "What API does this endpoint expose?"
   → Recon action=api, url="https://api.stripe.com/v1/charges"
   → API focus: response schema, auth detection, pagination, content type

3. "Check security headers on my site"
   → Recon action=security, url="https://mysite.com"
   → Security audit: present/missing headers, SSL cert, CORS, CSP grades

4. "Compare these two APIs"
   → Recon action=compare, url="https://api.openai.com", url2="https://api.anthropic.com"
   → Side-by-side comparison report

5. "Show my past recon scans"
   → Recon action=history
   → Lists all past scan reports

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "scan = full recon; api = API schema/auth/pagination focus; security = security headers/SSL audit; compare = two URLs side-by-side; history = list past scans",
      "enum": [
        "scan",
        "api",
        "security",
        "compare",
        "history"
      ],
      "type": "string"
    },
    "url": {
      "description": "The URL to scan",
      "type": "string"
    },
    "url2": {
      "description": "Second URL for compare action",
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `recon_agent.py` and embedded as the fenced Python below (sha256 3d26f7412310635f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `recon_agent.py` first:

```bash
python3 recon_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 recon_agent.py   # or on stdin
python3 recon_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@howardh/recon_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/recon_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@howardh/recon_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Recon — "Every URL has a story. I read it first." — Made by HOLO

URL intelligence scanner. Point it at any URL and get a full recon report:tech stack, security
headers, API schema, performance, SSL certificate, redirects. Every scan
produces a self-contained HTML report that auto-opens in your browser.

## 5 Usage Examples

1. "Recon https://api.github.com"
   → Recon action=scan, url="https://api.github.com"
   → Full scan: headers, tech stack, security, performance, SSL

2. "What API does this endpoint expose?"
   → Recon action=api, url="https://api.stripe.com/v1/charges"
   → API focus: response schema, auth detection, pagination, content type

3. "Check security headers on my site"
   → Recon action=security, url="https://mysite.com"
   → Security audit: present/missing headers, SSL cert, CORS, CSP grades

4. "Compare these two APIs"
   → Recon action=compare, url="https://api.openai.com", url2="https://api.anthropic.com"
   → Side-by-side comparison report

5. "Show my past recon scans"
   → Recon action=history
   → Lists all past scan reports
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@howardh/recon_agent",
    "version": "1.0.1",
    "display_name": "Recon",
    "description": "Scans any URL and produces an auto-opening HTML recon report covering tech stack, security headers, SSL, performance, and API schema.",
    "author": "Howard Hoy",
    "tags": ["recon", "url", "security", "api", "scanner", "headers", "ssl", "tech-stack"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

import json
import os
import re
import socket
import ssl
import time
import urllib.error
import urllib.request
import webbrowser
from datetime import datetime
from html import escape
from html.parser import HTMLParser

try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    from basic_agent import BasicAgent


class _MetaParser(HTMLParser):
    """Extract meta tags, title, and script sources from HTML."""
    def __init__(self):
        super().__init__()
        self.title = ""
        self._in_title = False
        self.meta = {}
        self.scripts = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self._in_title = True
        elif tag == "meta":
            name = a.get("name", a.get("property", "")).lower()
            content = a.get("content", "")
            if name and content:
                self.meta[name] = content
        elif tag == "script":
            src = a.get("src", "")
            if src:
                self.scripts.append(src)
        elif tag == "link":
            rel = a.get("rel", "")
            href = a.get("href", "")
            if href:
                self.links.append({"rel": rel, "href": href})

    def handle_data(self, data):
        if self._in_title:
            self.title += data

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False


class ReconAgent(BasicAgent):
    """Recon — 'Every URL has a story. I read it first.' — Made by HOLO"""

    def __init__(self):
        self.name = "Recon"
        self.metadata = {
            "name": self.name,
            "description": (
                "URL intelligence scanner. Point it at any URL to get a full recon "
                "report: tech stack, security headers, API schema, performance, SSL, "
                "redirects. Every scan produces an HTML report that auto-opens. "
                "action=scan for full recon, action=api for API focus, "
                "action=security for security audit, action=compare for side-by-side, "
                "action=history for past scans."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["scan", "api", "security", "compare", "history"],
                        "description": (
                            "scan = full recon; api = API schema/auth/pagination focus; "
                            "security = security headers/SSL audit; compare = two URLs side-by-side; "
                            "history = list past scans"
                        ),
                    },
                    "url": {
                        "type": "string",
                        "description": "The URL to scan",
                    },
                    "url2": {
                        "type": "string",
                        "description": "Second URL for compare action",
                    },
                },
                "required": ["action"],
            },
        }
        super().__init__()
        self._data_dir = os.path.join(
            os.path.dirname(os.path.dirname(__file__)), ".brainstem_data", "recon"
        )
        self._out_dir = os.path.join(
            os.path.dirname(os.path.dirname(__file__)), "deliverables"
        )

    # ------------------------------------------------------------------
    # Core scanner
    # ------------------------------------------------------------------
    def _fetch(self, url, timeout=10):
        """Fetch a URL and return structured results."""
        result = {
            "url": url,
            "timestamp": datetime.now().isoformat(),
            "status": None,
            "headers": {},
            "body_preview": "",
            "body_size": 0,
            "content_type": "",
            "response_time_ms": 0,
            "redirects": [],
            "error": None,
        }

        if not url.startswith(("http://", "https://")):
            url = "https://" + url
            result["url"] = url

        # Follow redirects manually to capture chain
        redirects = []
        current_url = url
        for _ in range(10):
            req = urllib.request.Request(current_url, headers={
                "User-Agent": "RAPP-Recon/1.0 (brainstem scanner)",
                "Accept": "application/json, text/html, */*",
            })
            start = time.time()
            try:
                resp = urllib.request.urlopen(req, timeout=timeout)
                result["response_time_ms"] = round((time.time() - start) * 1000)
                result["status"] = resp.status
                result["headers"] = {k.lower(): v for k, v in resp.getheaders()}
                result["content_type"] = result["headers"].get("content-type", "")
                body = resp.read(50000)
                result["body_size"] = len(body)
                try:
                    result["body_preview"] = body.decode("utf-8", errors="replace")[:5000]
                except Exception:
                    result["body_preview"] = str(body[:2000])
                break
            except urllib.error.HTTPError as e:
                result["response_time_ms"] = round((time.time() - start) * 1000)
                result["status"] = e.code
                result["headers"] = {k.lower(): v for k, v in e.headers.items()}
                result["content_type"] = result["headers"].get("content-type", "")
                try:
                    body = e.read(5000)
                    result["body_preview"] = body.decode("utf-8", errors="replace")
                except Exception:
                    pass
                break
            except urllib.error.URLError as e:
                result["error"] = str(e.reason)
                break
            except Exception as e:
                result["error"] = str(e)
                break

        result["redirects"] = redirects
        return result

    def _get_ssl_info(self, url):
        """Get SSL certificate information."""
        try:
            from urllib.parse import urlparse
            parsed = urlparse(url)
            hostname = parsed.hostname
            port = parsed.port or 443
            ctx = ssl.create_default_context()
            with ctx.wrap_socket(socket.socket(), server_hostname=hostname) as s:
                s.settimeout(5)
                s.connect((hostname, port))
                cert = s.getpeercert()
            return {
                "subject": dict(x[0] for x in cert.get("subject", ())),
                "issuer": dict(x[0] for x in cert.get("issuer", ())),
                "not_before": cert.get("notBefore", ""),
                "not_after": cert.get("notAfter", ""),
                "san": [x[1] for x in cert.get("subjectAltName", ())],
                "version": cert.get("version", ""),
            }
        except Exception as e:
            return {"error": str(e)}

    def _detect_tech(self, headers, body):
        """Detect technology stack from headers and body."""
        tech = []
        h = {k.lower(): v.lower() for k, v in headers.items()}
        server = h.get("server", "")
        powered = h.get("x-powered-by", "")

        if server:
            tech.append(("Server", server))
        if powered:
            tech.append(("Powered By", powered))
        if "x-aspnet-version" in h:
            tech.append(("ASP.NET", h["x-aspnet-version"]))
        if "x-drupal" in str(h):
            tech.append(("CMS", "Drupal"))
        if "wp-" in body.lower() or "wordpress" in body.lower():
            tech.append(("CMS", "WordPress"))
        if "next" in server or "_next" in body:
            tech.append(("Framework", "Next.js"))
        if "cloudflare" in server:
            tech.append(("CDN", "Cloudflare"))
        if "fastly" in h.get("via", ""):
            tech.append(("CDN", "Fastly"))
        if "akamai" in str(h):
            tech.append(("CDN", "Akamai"))
        if "x-amz" in str(h):
            tech.append(("Cloud", "AWS"))
        if "x-ms" in str(h) or "azure" in str(h):
            tech.append(("Cloud", "Azure"))
        if "x-goog" in str(h) or "gfe" in server:
            tech.append(("Cloud", "Google Cloud"))

        # Script-based detection
        script_tech = {
            "react": "React", "vue": "Vue.js", "angular": "Angular",
            "jquery": "jQuery", "bootstrap": "Bootstrap", "tailwind": "Tailwind",
            "gtag": "Google Analytics", "fbevents": "Facebook Pixel",
            "stripe": "Stripe", "intercom": "Intercom", "segment": "Segment",
        }
        body_lower = body.lower()
        for key, name in script_tech.items():
            if key in body_lower:
                tech.append(("Script", name))

        return tech

    def _analyze_security(self, headers, url):
        """Analyze security headers."""
        h = {k.lower(): v for k, v in headers.items()}
        checks = [
            ("strict-transport-security", "HSTS", "Forces HTTPS connections"),
            ("content-security-policy", "CSP", "Controls resource loading"),
            ("x-content-type-options", "X-Content-Type-Options", "Prevents MIME sniffing"),
            ("x-frame-options", "X-Frame-Options", "Prevents clickjacking"),
            ("x-xss-protection", "X-XSS-Protection", "XSS filter (legacy)"),
            ("referrer-policy", "Referrer-Policy", "Controls referrer info"),
            ("permissions-policy", "Permissions-Policy", "Controls browser features"),
            ("access-control-allow-origin", "CORS", "Cross-origin access control"),
        ]
        results = []
        for header, name, desc in checks:
            present = header in h
            value = h.get(header, "")
            results.append({
                "header": name,
                "present": present,
                "value": value[:100] if value else "",
                "description": desc,
            })
        # Grade
        present_count = sum(1 for r in results if r["present"])
        if present_count >= 7:
            grade = "A"
        elif present_count >= 5:
            grade = "B"
        elif present_count >= 3:
            grade = "C"
        elif present_count >= 1:
            grade = "D"
        else:
            grade = "F"
        return {"checks": results, "grade": grade, "present": present_count, "total": len(results)}

    def _analyze_api(self, result):
        """Analyze API-specific characteristics."""
        info = {
            "is_json": "json" in result.get("content_type", "").lower(),
            "auth_required": result.get("status") in (401, 403),
            "schema": None,
            "pagination": [],
            "rate_limit": {},
        }

        # Parse JSON schema
        if info["is_json"] and result.get("body_preview"):
            try:
                data = json.loads(result["body_preview"])
                info["schema"] = self._map_schema(data, depth=0)
            except (json.JSONDecodeError, ValueError):
                pass

        # Auth hints
        h = result.get("headers", {})
        auth_headers = [k for k in h if "auth" in k.lower() or "api-key" in k.lower() or "token" in k.lower()]
        if auth_headers:
            info["auth_hints"] = auth_headers

        # Rate limiting
        for k, v in h.items():
            kl = k.lower()
            if "ratelimit" in kl or "rate-limit" in kl or "retry" in kl:
                info["rate_limit"][k] = v

        # Pagination
        if "link" in h:
            info["pagination"].append(f"Link header: {h['link'][:100]}")
        body = result.get("body_preview", "")
        for pattern in ["next_page", "nextPage", "next_cursor", "offset", "page_token", "has_more"]:
            if pattern in body:
                info["pagination"].append(f"Found '{pattern}' in response body")

        return info

    def _map_schema(self, data, depth=0, max_depth=4):
        """Map JSON response to a type schema."""
        if depth > max_depth:
            return "..."
        if isinstance(data, dict):
            return {k: self._map_schema(v, depth + 1) for k, v in list(data.items())[:20]}
        elif isinstance(data, list):
            if data:
                return [self._map_schema(data[0], depth + 1)]
            return ["(empty)"]
        elif isinstance(data, bool):
            return "boolean"
        elif isinstance(data, int):
            return "integer"
        elif isinstance(data, float):
            return "number"
        elif isinstance(data, str):
            if len(data) > 50:
                return f"string({len(data)})"
            return f'"{data[:30]}"'
        elif data is None:
            return "null"
        return str(type(data).__name__)

    # ------------------------------------------------------------------
    # HTML Report Generator
    # ------------------------------------------------------------------
    def _render_report(self, title, sections):
        """Render an HTML report from sections."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        body_html = ""
        for sec in sections:
            body_html += f'<div class="section"><h2>{sec["title"]}</h2>{sec["content"]}</div>\n'

        return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Recon — {escape(title)}</title>
<style>
  body{{margin:0;padding:24px;font-family:'Segoe UI',system-ui,sans-serif;background:#f5f5f5;color:#24292f;max-width:900px;margin:0 auto}}
  h1{{font-size:22px;margin-bottom:4px}}
  .subtitle{{font-size:13px;color:#57606a;margin-bottom:20px}}
  .section{{background:#fff;border:1px solid #ddd;border-radius:12px;padding:16px 20px;margin-bottom:14px}}
  .section h2{{font-size:15px;color:#0969da;margin:0 0 10px}}
  table{{width:100%;border-collapse:collapse;font-size:13px}}
  th{{text-align:left;padding:6px 8px;border-bottom:2px solid #0969da;font-size:11px;text-transform:uppercase;color:#0969da}}
  td{{padding:5px 8px;border-bottom:1px solid #eee;vertical-align:top}}
  .pass{{color:#1a7f37;font-weight:700}}.fail{{color:#cf222e;font-weight:700}}
  .grade{{display:inline-block;font-size:28px;font-weight:700;width:48px;height:48px;line-height:48px;text-align:center;border-radius:12px;color:#fff}}
  .grade-A{{background:#1a7f37}}.grade-B{{background:#2da44e}}.grade-C{{background:#bf8700}}.grade-D{{background:#cf222e}}.grade-F{{background:#82071e}}
  .mono{{font-family:'Cascadia Code','Fira Code',monospace;font-size:12px;background:#f0f1f3;padding:2px 6px;border-radius:4px}}
  pre{{background:#f0f1f3;border:1px solid #ddd;border-radius:8px;padding:12px;font-size:12px;overflow-x:auto;line-height:1.5}}
  .tag{{display:inline-block;font-size:11px;padding:2px 8px;border-radius:10px;font-weight:600;margin:1px}}
  .tag-tech{{background:#dbeafe;color:#1e40af}}.tag-warn{{background:#fff3cd;color:#856404}}.tag-ok{{background:#d1fae5;color:#065f46}}
  .kv{{display:flex;gap:8px;padding:3px 0;border-bottom:1px solid #f0f0f0}}.kv .k{{font-weight:600;min-width:140px;color:#57606a;font-size:12px}}.kv .v{{font-size:12px;word-break:break-all}}
  .compare{{display:flex;gap:16px}}.compare .col{{flex:1}}
  .footer{{text-align:center;font-size:11px;color:#57606a;margin-top:20px;padding:12px;border-top:1px solid #ddd}}
</style>
</head>
<body>
<h1>🔍 Recon — {escape(title)}</h1>
<div class="subtitle">Scanned {timestamp} · Made by HOLO</div>
{body_html}
<div class="footer">Recon — URL Intelligence Scanner · Made by HOLO · RAPP Brainstem</div>
</body>
</html>"""

    def _kv(self, key, value):
        return f'<div class="kv"><div class="k">{escape(str(key))}</div><div class="v">{escape(str(value))}</div></div>'

    def _save_and_open(self, html, slug):
        os.makedirs(self._out_dir, exist_ok=True)
        slug = re.sub(r'[^a-z0-9]+', '-', slug.lower()).strip('-')[:40]
        path = os.path.join(self._out_dir, f"recon-{slug}.html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        webbrowser.open(f"file://{os.path.abspath(path)}")

        # Save to history
        os.makedirs(self._data_dir, exist_ok=True)
        history_file = os.path.join(self._data_dir, "history.json")
        history = []
        if os.path.isfile(history_file):
            try:
                with open(history_file, "r") as f:
                    history = json.load(f)
            except (json.JSONDecodeError, OSError):
                pass
        history.append({"slug": slug, "path": path, "timestamp": datetime.now().isoformat()})
        with open(history_file, "w") as f:
            json.dump(history[-50:], f, indent=2)

        return path

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------
    def _action_scan(self, url="", **kwargs):
        if not url:
            return "Please provide a URL to scan. Example: `url=https://api.github.com`"

        result = self._fetch(url)
        if result["error"]:
            return f"❌ Failed to reach {url}: {result['error']}"

        ssl_info = self._get_ssl_info(url) if url.startswith("https") else {}
        tech = self._detect_tech(result["headers"], result.get("body_preview", ""))
        security = self._analyze_security(result["headers"], url)
        api_info = self._analyze_api(result)

        sections = []

        # Overview
        overview = f"""
        {self._kv("URL", result["url"])}
        {self._kv("Status", f'{result["status"]} {"✅" if result["status"] == 200 else "⚠️"}')}
        {self._kv("Content-Type", result["content_type"])}
        {self._kv("Response Time", f'{result["response_time_ms"]}ms')}
        {self._kv("Body Size", f'{result["body_size"]:,} bytes')}
        """
        sections.append({"title": "📊 Overview", "content": overview})

        # Tech Stack
        if tech:
            tech_html = "".join(f'<span class="tag tag-tech">{escape(cat)}: {escape(val)}</span> ' for cat, val in tech)
            sections.append({"title": "🔧 Tech Stack", "content": tech_html})

        # Security
        sec_rows = ""
        for check in security["checks"]:
            status = f'<span class="pass">✅ {escape(check["value"][:60])}</span>' if check["present"] else '<span class="fail">❌ Missing</span>'
            sec_rows += f'<tr><td><b>{escape(check["header"])}</b></td><td>{status}</td><td style="font-size:11px;color:#57606a">{escape(check["description"])}</td></tr>'
        grade_class = f'grade-{security["grade"]}'
        sec_html = f'<div style="display:flex;align-items:center;gap:16px;margin-bottom:12px"><span class="grade {grade_class}">{security["grade"]}</span><span>{security["present"]}/{security["total"]} headers present</span></div>'
        sec_html += f'<table><tr><th>Header</th><th>Status</th><th>Purpose</th></tr>{sec_rows}</table>'
        sections.append({"title": "🛡️ Security Headers", "content": sec_html})

        # SSL
        if ssl_info and "error" not in ssl_info:
            ssl_html = f"""
            {self._kv("Issuer", ssl_info.get("issuer", {}).get("organizationName", "Unknown"))}
            {self._kv("Subject", ssl_info.get("subject", {}).get("commonName", "Unknown"))}
            {self._kv("Valid Until", ssl_info.get("not_after", "Unknown"))}
            {self._kv("SANs", ", ".join(ssl_info.get("san", [])[:5]))}
            """
            sections.append({"title": "🔒 SSL Certificate", "content": ssl_html})

        # API Analysis
        if api_info["is_json"]:
            api_html = ""
            if api_info.get("auth_required"):
                api_html += '<span class="tag tag-warn">🔑 Authentication Required</span> '
            if api_info.get("auth_hints"):
                api_html += f'<span class="tag tag-warn">Auth Headers: {", ".join(api_info["auth_hints"])}</span> '
            if api_info.get("rate_limit"):
                for k, v in api_info["rate_limit"].items():
                    api_html += f'{self._kv(k, v)}'
            if api_info.get("pagination"):
                api_html += "<br><b>Pagination:</b> " + ", ".join(api_info["pagination"])
            if api_info.get("schema"):
                api_html += f'<br><b>Response Schema:</b><pre>{escape(json.dumps(api_info["schema"], indent=2))}</pre>'
            sections.append({"title": "🔌 API Analysis", "content": api_html})

        # Headers
        header_html = "".join(self._kv(k, v) for k, v in sorted(result["headers"].items()))
        sections.append({"title": "📋 All Response Headers", "content": header_html})

        # Parse HTML if applicable
        if "html" in result.get("content_type", "").lower() and result.get("body_preview"):
            parser = _MetaParser()
            try:
                parser.feed(result["body_preview"])
            except Exception:
                pass
            if parser.title or parser.meta:
                seo_html = ""
                if parser.title:
                    seo_html += self._kv("Title", parser.title.strip())
                for key in ["description", "og:title", "og:description", "og:image", "twitter:card"]:
                    if key in parser.meta:
                        seo_html += self._kv(key, parser.meta[key])
                if parser.scripts:
                    seo_html += self._kv("Scripts", f"{len(parser.scripts)} external scripts")
                sections.append({"title": "🔍 SEO & Meta", "content": seo_html})

        from urllib.parse import urlparse
        host = urlparse(url).hostname or "scan"
        html = self._render_report(host, sections)
        path = self._save_and_open(html, host)

        return (
            f"## ✅ Recon Complete — {url}\n\n"
            f"**Status:** {result['status']} · **Time:** {result['response_time_ms']}ms · "
            f"**Security Grade:** {security['grade']} ({security['present']}/{security['total']})\n\n"
            f"**Report:** `{path}`\n\n"
            f"Opened in browser. — Made by HOLO"
        )

    def _action_api(self, url="", **kwargs):
        if not url:
            return "Please provide an API URL. Example: `url=https://api.github.com`"

        result = self._fetch(url)
        if result["error"]:
            return f"❌ Failed to reach {url}: {result['error']}"

        api_info = self._analyze_api(result)
        sections = []

        # Overview
        overview = f"""
        {self._kv("URL", result["url"])}
        {self._kv("Status", f'{result["status"]} {"✅" if result["status"] == 200 else "⚠️"}')}
        {self._kv("Content-Type", result["content_type"])}
        {self._kv("Response Time", f'{result["response_time_ms"]}ms')}
        {self._kv("Is JSON", "✅ Yes" if api_info["is_json"] else "❌ No")}
        """
        sections.append({"title": "📊 Endpoint Overview", "content": overview})

        # Auth
        auth_html = ""
        if api_info.get("auth_required"):
            auth_html += '<span class="tag tag-warn">🔑 Authentication Required (401/403)</span><br>'
        if api_info.get("auth_hints"):
            auth_html += "Auth-related headers: " + ", ".join(f'<span class="mono">{h}</span>' for h in api_info["auth_hints"])
        else:
            auth_html += '<span class="tag tag-ok">No auth required for this endpoint</span>'
        sections.append({"title": "🔑 Authentication", "content": auth_html})

        # Rate Limits
        if api_info.get("rate_limit"):
            rl_html = "".join(self._kv(k, v) for k, v in api_info["rate_limit"].items())
            sections.append({"title": "⏱️ Rate Limiting", "content": rl_html})

        # Pagination
        if api_info.get("pagination"):
            pag_html = "<ul>" + "".join(f"<li>{escape(p)}</li>" for p in api_info["pagination"]) + "</ul>"
            sections.append({"title": "📄 Pagination", "content": pag_html})

        # Schema
        if api_info.get("schema"):
            schema_html = f'<pre>{escape(json.dumps(api_info["schema"], indent=2))}</pre>'
            sections.append({"title": "📐 Response Schema", "content": schema_html})

        # Discovery
        disc_html = ""
        base_url = url.rstrip("/").rsplit("/", 1)[0] if "/" in url.split("//", 1)[-1] else url
        for path in ["/docs", "/swagger.json", "/openapi.json", "/api-docs", "/.well-known/openid-configuration"]:
            disc_html += f'<div class="kv"><div class="k"><span class="mono">{path}</span></div><div class="v">Try: <a href="{base_url}{path}" target="_blank">{base_url}{path}</a></div></div>'
        sections.append({"title": "🔎 API Discovery Links", "content": disc_html})

        from urllib.parse import urlparse
        host = urlparse(url).hostname or "api"
        html = self._render_report(f"API: {host}", sections)
        path = self._save_and_open(html, f"api-{host}")

        return (
            f"## ✅ API Recon Complete — {url}\n\n"
            f"**Status:** {result['status']} · **JSON:** {'Yes' if api_info['is_json'] else 'No'} · "
            f"**Auth Required:** {'Yes' if api_info.get('auth_required') else 'No'}\n\n"
            f"**Report:** `{path}`\n\nOpened in browser. — Made by HOLO"
        )

    def _action_security(self, url="", **kwargs):
        if not url:
            return "Please provide a URL to audit. Example: `url=https://mysite.com`"

        result = self._fetch(url)
        if result["error"]:
            return f"❌ Failed to reach {url}: {result['error']}"

        security = self._analyze_security(result["headers"], url)
        ssl_info = self._get_ssl_info(url) if url.startswith("https") else {}
        sections = []

        # Grade
        grade_class = f'grade-{security["grade"]}'
        grade_html = f'<div style="display:flex;align-items:center;gap:20px"><span class="grade {grade_class}" style="font-size:40px;width:64px;height:64px;line-height:64px">{security["grade"]}</span><div><b>{security["present"]}/{security["total"]}</b> security headers present<br><span style="font-size:12px;color:#57606a">A=7+ B=5-6 C=3-4 D=1-2 F=0</span></div></div>'
        sections.append({"title": "🏆 Security Grade", "content": grade_html})

        # Header checks
        sec_rows = ""
        for check in security["checks"]:
            if check["present"]:
                status = f'<span class="pass">✅ Present</span>'
                val = f'<br><span class="mono" style="font-size:11px">{escape(check["value"][:80])}</span>' if check["value"] else ""
            else:
                status = '<span class="fail">❌ Missing</span>'
                val = ""
            sec_rows += f'<tr><td><b>{escape(check["header"])}</b></td><td>{status}{val}</td><td style="font-size:11px;color:#57606a">{escape(check["description"])}</td></tr>'
        sections.append({"title": "🛡️ Security Headers", "content": f'<table><tr><th>Header</th><th>Status</th><th>Purpose</th></tr>{sec_rows}</table>'})

        # SSL
        if ssl_info and "error" not in ssl_info:
            ssl_html = f"""
            {self._kv("Issuer", ssl_info.get("issuer", {}).get("organizationName", "Unknown"))}
            {self._kv("Subject", ssl_info.get("subject", {}).get("commonName", "Unknown"))}
            {self._kv("Valid From", ssl_info.get("not_before", "Unknown"))}
            {self._kv("Valid Until", ssl_info.get("not_after", "Unknown"))}
            {self._kv("SANs", ", ".join(ssl_info.get("san", [])[:10]))}
            """
            sections.append({"title": "🔒 SSL Certificate", "content": ssl_html})
        elif not url.startswith("https"):
            sections.append({"title": "🔒 SSL", "content": '<span class="fail">❌ Not using HTTPS!</span>'})

        from urllib.parse import urlparse
        host = urlparse(url).hostname or "security"
        html = self._render_report(f"Security: {host}", sections)
        path = self._save_and_open(html, f"sec-{host}")

        return (
            f"## ✅ Security Audit Complete — {url}\n\n"
            f"**Grade: {security['grade']}** ({security['present']}/{security['total']} headers)\n\n"
            f"**Report:** `{path}`\n\nOpened in browser. — Made by HOLO"
        )

    def _action_compare(self, url="", url2="", **kwargs):
        if not url or not url2:
            return "Please provide two URLs. Example: `url=https://api.openai.com url2=https://api.anthropic.com`"

        r1 = self._fetch(url)
        r2 = self._fetch(url2)
        s1 = self._analyze_security(r1.get("headers", {}), url)
        s2 = self._analyze_security(r2.get("headers", {}), url2)

        def col(result, security):
            html = f"""
            {self._kv("Status", result.get("status", "Error"))}
            {self._kv("Response Time", f'{result.get("response_time_ms", "?")}ms')}
            {self._kv("Content-Type", result.get("content_type", "?"))}
            {self._kv("Body Size", f'{result.get("body_size", 0):,} bytes')}
            {self._kv("Security Grade", security["grade"])}
            {self._kv("Security Headers", f'{security["present"]}/{security["total"]}')}
            """
            return html

        sections = [{
            "title": "⚔️ Side-by-Side Comparison",
            "content": f'<div class="compare"><div class="col"><h3 style="color:#0969da">{escape(url)}</h3>{col(r1, s1)}</div><div class="col"><h3 style="color:#0969da">{escape(url2)}</h3>{col(r2, s2)}</div></div>'
        }]

        html = self._render_report(f"Compare", sections)
        path = self._save_and_open(html, "compare")

        return (
            f"## ✅ Comparison Complete\n\n"
            f"| | {url} | {url2} |\n|---|---|---|\n"
            f"| Status | {r1.get('status')} | {r2.get('status')} |\n"
            f"| Time | {r1.get('response_time_ms')}ms | {r2.get('response_time_ms')}ms |\n"
            f"| Security | {s1['grade']} | {s2['grade']} |\n\n"
            f"**Report:** `{path}`\n\nOpened in browser. — Made by HOLO"
        )

    def _action_history(self, **kwargs):
        history_file = os.path.join(self._data_dir, "history.json")
        if not os.path.isfile(history_file):
            return "No recon history yet. Run a scan first!"
        try:
            with open(history_file, "r") as f:
                history = json.load(f)
        except (json.JSONDecodeError, OSError):
            return "No recon history yet."

        lines = ["## 📜 Recon History — Made by HOLO\n"]
        for entry in reversed(history[-20:]):
            lines.append(f"- **{entry['slug']}** — {entry['timestamp'][:16]} — `{entry['path']}`")
        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Perform
    # ------------------------------------------------------------------
    def perform(self, action="scan", url="", url2="", **kwargs):
        dispatch = {
            "scan": self._action_scan,
            "api": self._action_api,
            "security": self._action_security,
            "compare": self._action_compare,
            "history": self._action_history,
        }
        handler = dispatch.get(action, self._action_scan)
        return handler(url=url, url2=url2)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
