---
name: "rar-kody-w-wp-publish"
description: "Publish or update a post on a self-hosted WordPress site via the REST API. Idempotent by slug, so re-running updates instead of duplicating. Credentials come from WP_URL / WP_USER / WP_APP_PASSWORD in the environment and are never stored."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/wp_publish_agent", "rar_sha256": "0d2e51f233adabe41c5be35467adf84009cd0fd7a424bfaeee3fd83c807c7fb4", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Kody Wildfeuer", "tags": ["wordpress", "publishing", "rest-api", "blog", "idempotent"]}
---

WordPress Publish — Publish or update a post on a self-hosted WordPress site via the REST API.

The RAR lifecycle receipt and registry `_sha256` bind the exact published bytes
so skill drift is detectable without a self-referential digest in this file.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "whoami | post | update | list",
      "type": "string"
    },
    "categories": {
      "description": "Comma-separated category names",
      "type": "string"
    },
    "content": {
      "description": "Markdown or HTML body",
      "type": "string"
    },
    "excerpt": {
      "description": "Optional excerpt / summary",
      "type": "string"
    },
    "slug": {
      "description": "URL slug; derived from the title if omitted",
      "type": "string"
    },
    "status": {
      "description": "draft | publish | pending | private",
      "type": "string"
    },
    "tags": {
      "description": "Comma-separated tag names",
      "type": "string"
    },
    "title": {
      "description": "Post title",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `wp_publish_agent.py` and embedded as the fenced Python below (sha256 0d2e51f233adabe4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `wp_publish_agent.py` first:

```bash
python3 wp_publish_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 wp_publish_agent.py   # or on stdin
python3 wp_publish_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/wp_publish_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/wp_publish_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/wp_publish_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""WordPress Publish — Publish or update a post on a self-hosted WordPress site via the REST API.

The RAR lifecycle receipt and registry `_sha256` bind the exact published bytes
so skill drift is detectable without a self-referential digest in this file.
"""

from __future__ import annotations

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/wp_publish_agent",
    "version": "1.0.1",
    "display_name": "WordPress Publish",
    "description": "Publish or update a post on a self-hosted WordPress site via the REST API. Idempotent by slug, so re-running updates instead of duplicating. Credentials are read from the environment and never stored.",
    "author": "Kody Wildfeuer",
    "tags": ['wordpress', 'publishing', 'rest-api', 'blog', 'idempotent'],
    "category": "integrations",
    "quality_tier": "community",
    "requires_env": ['WP_URL', 'WP_USER', 'WP_APP_PASSWORD'],
    "dependencies": ["@rapp/basic_agent"],
}

import argparse, base64, json, os, re, sys, urllib.error, urllib.parse, urllib.request
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except ImportError:
  try:
    from basic_agent import BasicAgent
  except ImportError:
    class BasicAgent:
        def __init__(self, name=None, metadata=None):
            if name is not None: self.name = name
            if metadata is not None: self.metadata = metadata
        def perform(self, **kwargs): return "Not implemented."


def _creds():
    url = (os.environ.get("WP_URL") or "").rstrip("/")
    user = os.environ.get("WP_USER") or ""
    pw = os.environ.get("WP_APP_PASSWORD") or ""
    missing = [n for n, v in [("WP_URL", url), ("WP_USER", user), ("WP_APP_PASSWORD", pw)] if not v]
    if missing:
        raise SystemExit("missing environment variable(s): " + ", ".join(missing))
    return url, user, pw


def _call(method, path, payload=None, params=None):
    url, user, pw = _creds()
    endpoint = f"{url}/wp-json/wp/v2/{path.lstrip('/')}"
    if params:
        endpoint += "?" + urllib.parse.urlencode(params)
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(endpoint, data=data, method=method)
    token = base64.b64encode(f"{user}:{pw}".encode()).decode()
    req.add_header("Authorization", "Basic " + token)
    req.add_header("Content-Type", "application/json")
    req.add_header("User-Agent", "wp-publish-skill/1.0")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        body = e.read().decode()[:500]
        try:
            j = json.loads(body)
            raise SystemExit(f"WordPress error {e.code}: {j.get('code')} — {j.get('message')}")
        except (ValueError, AttributeError):
            raise SystemExit(f"WordPress error {e.code}: {body}")
    except urllib.error.URLError as e:
        raise SystemExit(f"could not reach {url}: {e.reason}")


def md_to_html(text: str) -> str:
    """Small dependency-free markdown -> HTML. Passes real HTML straight through."""
    if re.search(r"^\s*<(h[1-6]|p|div|section|article|ul|ol|figure)\b", text, re.I | re.M):
        return text

    blocks, fences = [], []
    def _stash(m):
        fences.append(m.group(2))
        return f"\x00FENCE{len(fences)-1}\x00"
    text = re.sub(r"```(\w*)\n(.*?)```", _stash, text, flags=re.S)

    def inline(s):
        s = (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", s)
        s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
        return s

    for raw in re.split(r"\n{2,}", text.strip()):
        b = raw.strip()
        if not b:
            continue
        if b.startswith("\x00FENCE"):
            blocks.append(b)
            continue
        h = re.match(r"^(#{1,6})\s+(.*)$", b)
        if h:
            lvl = len(h.group(1))
            blocks.append(f"<h{lvl}>{inline(h.group(2))}</h{lvl}>")
            continue
        if all(l.lstrip().startswith(("- ", "* ")) for l in b.splitlines()):
            items = "".join(f"<li>{inline(l.lstrip()[2:])}</li>" for l in b.splitlines())
            blocks.append(f"<ul>{items}</ul>")
            continue
        if all(re.match(r"^\s*\d+\.\s", l) for l in b.splitlines()):
            ordered = [
                re.sub(r"^\s*\d+\.\s+", "", line)
                for line in b.splitlines()
            ]
            items = "".join(
                f"<li>{inline(item)}</li>"
                for item in ordered
            )
            blocks.append(f"<ol>{items}</ol>")
            continue
        if all(l.lstrip().startswith(">") for l in b.splitlines()):
            inner = " ".join(l.lstrip().lstrip(">").strip() for l in b.splitlines())
            blocks.append(f"<blockquote><p>{inline(inner)}</p></blockquote>")
            continue
        if b.strip() in ("---", "***", "___"):
            blocks.append("<hr />")
            continue
        blocks.append("<p>" + inline(b).replace("\n", "<br />") + "</p>")

    html = "\n\n".join(blocks)
    for i, code in enumerate(fences):
        esc = code.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        html = html.replace(f"\x00FENCE{i}\x00", f"<pre><code>{esc}</code></pre>")
    return html


def _slugify(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")[:80]


def _term_ids(kind, names):
    """Resolve tag/category names to ids, creating any that don't exist."""
    ids = []
    for name in [n.strip() for n in names if n.strip()]:
        found = _call("GET", kind, params={"search": name, "per_page": 20})
        hit = next((t for t in found if t["name"].lower() == name.lower()
                    or t["slug"] == _slugify(name)), None)
        ids.append(hit["id"] if hit else _call("POST", kind, {"name": name})["id"])
    return ids


def find_by_slug(slug):
    for status in ("publish", "draft,pending,future,private"):
        hits = _call("GET", "posts", params={"slug": slug, "status": status, "per_page": 5})
        if hits:
            return hits[0]
    return None


def whoami():
    me = _call("GET", "users/me", params={"context": "edit"})
    caps = me.get("capabilities") or {}
    return (f"authenticated as {me.get('name')} (id {me.get('id')})\n"
            f"  publish_posts: {bool(caps.get('publish_posts'))}\n"
            f"  edit_posts:    {bool(caps.get('edit_posts'))}\n"
            f"  site:          {os.environ.get('WP_URL')}")


def publish(title, content, slug=None, tags=None, categories=None,
            status="draft", excerpt=None, update=False):
    slug = slug or _slugify(title)
    existing = find_by_slug(slug)
    if existing and not update:
        raise SystemExit(
            f"a post already exists at slug '{slug}' (id {existing['id']}, "
            f"{existing.get('status')}).\nUse update instead — refusing to create a duplicate."
        )
    payload = {"title": title, "content": md_to_html(content), "slug": slug, "status": status}
    if excerpt:
        payload["excerpt"] = excerpt
    if tags:
        payload["tags"] = _term_ids("tags", tags)
    if categories:
        payload["categories"] = _term_ids("categories", categories)
    if existing:
        res = _call("POST", f"posts/{existing['id']}", payload)
        verb = "updated"
    else:
        res = _call("POST", "posts", payload)
        verb = "created"
    return f"{verb} [{res.get('status')}] {res.get('link')}\n  id {res.get('id')}  slug {res.get('slug')}"


class WordPressPublishAgent(BasicAgent):
    def __init__(self):
        self.name = "WordPressPublish"
        self.metadata = {
            "name": self.name,
            "description": ("Publish or update a post on a self-hosted WordPress site via the REST "
                            "API. Idempotent by slug, so re-running updates instead of duplicating. "
                            "Credentials come from WP_URL / WP_USER / WP_APP_PASSWORD in the "
                            "environment and are never stored."),
            "parameters": {"type": "object", "properties": {
                "action": {"type": "string", "description": "whoami | post | update | list"},
                "title": {"type": "string", "description": "Post title"},
                "content": {"type": "string", "description": "Markdown or HTML body"},
                "slug": {"type": "string", "description": "URL slug; derived from the title if omitted"},
                "tags": {"type": "string", "description": "Comma-separated tag names"},
                "categories": {"type": "string", "description": "Comma-separated category names"},
                "status": {"type": "string", "description": "draft | publish | pending | private"},
                "excerpt": {"type": "string", "description": "Optional excerpt / summary"},
            }, "required": ["action"]},
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kw):
        action = (kw.get("action") or "whoami").strip().lower()
        split = lambda s: [x for x in (s or "").split(",") if x.strip()]
        try:
            if action == "whoami":
                return whoami()
            if action == "list":
                posts = _call("GET", "posts", params={"per_page": 10, "status": "publish,draft"})
                return "\n".join(f"[{p['status']}] {p['id']}  {p['slug']}  — "
                                 f"{re.sub('<[^>]+>', '', p['title']['rendered'])}" for p in posts) or "(no posts)"
            if action in ("post", "update"):
                if not kw.get("title") or not kw.get("content"):
                    return "title and content are both required."
                return publish(kw["title"], kw["content"], kw.get("slug"),
                               split(kw.get("tags")), split(kw.get("categories")),
                               kw.get("status") or "draft", kw.get("excerpt"),
                               update=(action == "update"))
            return f"unknown action '{action}' — use whoami, post, update or list."
        except SystemExit as e:
            return str(e)


def main():
    ap = argparse.ArgumentParser(prog="wp", description="Publish to WordPress.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("whoami")
    lst = sub.add_parser("list"); lst.add_argument("--count", type=int, default=10)
    for name in ("post", "update"):
        p = sub.add_parser(name)
        p.add_argument("--title"); p.add_argument("--file"); p.add_argument("--content")
        p.add_argument("--slug"); p.add_argument("--tags", default=""); p.add_argument("--categories", default="")
        p.add_argument("--status", default="draft"); p.add_argument("--excerpt")
    a = ap.parse_args()

    if a.cmd == "whoami":
        print(whoami()); return 0
    if a.cmd == "list":
        posts = _call("GET", "posts", params={"per_page": a.count, "status": "publish,draft"})
        for p in posts:
            print(f"[{p['status']:<7}] {p['id']:>5}  {p['slug'][:44]:<44} {re.sub('<[^>]+>','',p['title']['rendered'])[:50]}")
        return 0

    body = Path(a.file).read_text() if a.file else (a.content or "")
    if not body:
        raise SystemExit("need --file or --content")
    title = a.title
    if not title:
        m = re.search(r"^#\s+(.+)$", body, re.M)
        title = m.group(1).strip() if m else None
    if not title:
        raise SystemExit("need --title (or a leading '# Heading' in the file)")
    print(publish(title, body, a.slug, a.tags.split(","), a.categories.split(","),
                  a.status, a.excerpt, update=(a.cmd == "update")))
    return 0


if __name__ == "__main__":
    if len(sys.argv) == 1:
        print(WordPressPublishAgent().perform(action="whoami"))
    else:
        sys.exit(main())
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
