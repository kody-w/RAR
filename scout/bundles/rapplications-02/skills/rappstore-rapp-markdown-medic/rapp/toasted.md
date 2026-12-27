---
name: "rappstore-rapp-markdown-medic"
description: "Check a markdown file or docs folder for broken relative links and images, skipped heading levels, duplicate anchors; or generate a table of contents. Never makes network calls."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/markdown-medic", "rar_sha256": "68c349d82161b59278bb31dbbafad199f23d1cabba2487c9d0d79f0dfc68882f", "source_kind": "federated-rapplication", "source_commit": null, "tags": ["docs", "markdown", "lint", "links", "local-first", "singleton"]}
---

Markdown Medic — find what's broken in a docs tree before a reader does.

Four checks that catch the things people actually hit:

    links      relative links and image paths that point at nothing
    headings   skipped levels (h2 -> h4) and duplicate anchors
    toc        generate a table of contents with GitHub-style anchors
    stats      per-file size, heading depth, link and code-fence counts

No network by default: only relative links are resolved, because those are the
ones you broke. External URLs are counted but never fetched — a docs linter
that makes network calls is slow, flaky, and fails in CI for reasons that have
nothing to do with your docs.

WHY DUPLICATE ANCHORS MATTER

Two headings with the same text generate the same anchor, so every link to the
second one silently lands on the first. Nothing errors. The page just quietly
sends readers to the wrong section, and it survives every review because the
link "works".

WHY SKIPPED HEADING LEVELS MATTER

h2 -> h4 renders fine and reads fine. It breaks screen-reader navigation and
every tool that builds structure from headings, which is most of them.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "Which check to run.",
      "enum": [
        "links",
        "headings",
        "toc",
        "stats"
      ],
      "type": "string"
    },
    "path": {
      "description": "A .md file or a folder of them.",
      "type": "string"
    }
  },
  "required": [
    "action",
    "path"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `markdown_medic_agent.py` and embedded as the fenced Python below (sha256 68c349d82161b592…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `markdown_medic_agent.py` first:

```bash
python3 markdown_medic_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 markdown_medic_agent.py   # or on stdin
python3 markdown_medic_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
"""Markdown Medic — find what's broken in a docs tree before a reader does.

Four checks that catch the things people actually hit:

    links      relative links and image paths that point at nothing
    headings   skipped levels (h2 -> h4) and duplicate anchors
    toc        generate a table of contents with GitHub-style anchors
    stats      per-file size, heading depth, link and code-fence counts

No network by default: only relative links are resolved, because those are the
ones you broke. External URLs are counted but never fetched — a docs linter
that makes network calls is slow, flaky, and fails in CI for reasons that have
nothing to do with your docs.

WHY DUPLICATE ANCHORS MATTER

Two headings with the same text generate the same anchor, so every link to the
second one silently lands on the first. Nothing errors. The page just quietly
sends readers to the wrong section, and it survives every review because the
link "works".

WHY SKIPPED HEADING LEVELS MATTER

h2 -> h4 renders fine and reads fine. It breaks screen-reader navigation and
every tool that builds structure from headings, which is most of them.
"""

import json
import os
import re
import sys

try:
    from agents.basic_agent import BasicAgent
except ImportError:  # standalone — no brainstem required
    class BasicAgent:
        def __init__(self, name=None, metadata=None):
            if name:
                self.name = name
            if metadata:
                self.metadata = metadata

        def perform(self, **kwargs):
            return "Not implemented."

        def to_tool(self):
            return {"type": "function", "function": {
                "name": self.name,
                "description": self.metadata.get("description", ""),
                "parameters": self.metadata.get("parameters", {})}}


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/markdown-medic",
    "tier": "core",
    "trust": "community",
    "version": "1.0.0",
    "tags": ["docs", "markdown", "lint", "links", "local-first", "singleton"],
    "example_call": {
        "args": {"action": "links", "path": "./docs"},
        "note": "Find relative links and images that point at nothing.",
    },
}

LINK = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.M)
FENCE = re.compile(r"^```", re.M)
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "dist", "build", "site"}


def _md_files(path):
    if os.path.isfile(path):
        return [path]
    out = []
    for root, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        out += [os.path.join(root, f) for f in files
                if f.lower().endswith((".md", ".markdown"))]
    return sorted(out)


def _anchor(text):
    """GitHub's rule: lowercase, strip anything not alnum/space/hyphen, spaces
    to hyphens. Reimplemented rather than guessed because a wrong anchor makes
    the whole TOC subtly useless."""
    t = re.sub(r"`([^`]*)`", r"\1", text)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = t.strip().lower()
    t = re.sub(r"[^\w\s-]", "", t)
    return re.sub(r"\s+", "-", t)


def _strip_code(text):
    """Links inside fenced code are examples, not links. Counting them produces
    false 'broken link' reports and teaches people to ignore the tool."""
    return re.sub(r"```.*?```", "", text, flags=re.S)


class MarkdownMedicAgent(BasicAgent):
    def __init__(self):
        self.name = "MarkdownMedic"
        self.metadata = {
            "name": self.name,
            "description": (
                "Check a markdown file or docs folder for broken relative links "
                "and images, skipped heading levels, duplicate anchors; or "
                "generate a table of contents. Never makes network calls."),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string",
                               "enum": ["links", "headings", "toc", "stats"],
                               "description": "Which check to run."},
                    "path": {"type": "string",
                             "description": "A .md file or a folder of them."},
                },
                "required": ["action", "path"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        action, path = kwargs.get("action"), kwargs.get("path")
        if not path or not os.path.exists(path):
            return json.dumps({"status": "error",
                               "message": f"not found: {path}"}, indent=2)
        files = _md_files(path)
        if not files:
            return json.dumps({"status": "ok", "files": 0,
                               "note": "no .md files found"}, indent=2)
        base = path if os.path.isdir(path) else os.path.dirname(path) or "."

        try:
            if action == "links":
                broken, ext, ok = [], 0, 0
                for f in files:
                    body = _strip_code(open(f, encoding="utf-8", errors="ignore").read())
                    for bang, text, href in LINK.findall(body):
                        if href.startswith(("http://", "https://", "mailto:", "#")):
                            ext += 1
                            continue
                        target = os.path.normpath(
                            os.path.join(os.path.dirname(f), href.split("#")[0]))
                        if href.split("#")[0] and not os.path.exists(target):
                            broken.append({"file": os.path.relpath(f, base),
                                           "kind": "image" if bang else "link",
                                           "text": text[:40], "href": href})
                        else:
                            ok += 1
                return json.dumps({
                    "status": "ok", "files": len(files), "broken": len(broken),
                    "relative_ok": ok, "external_not_checked": ext,
                    "findings": broken[:100],
                    "note": "External URLs are counted, never fetched — a linter "
                            "that makes network calls fails in CI for reasons "
                            "unrelated to your docs.",
                }, indent=2)

            if action == "headings":
                issues = []
                for f in files:
                    body = _strip_code(open(f, encoding="utf-8", errors="ignore").read())
                    hs = HEADING.findall(body)
                    seen, prev = {}, 0
                    for hashes, text in hs:
                        lvl = len(hashes)
                        if prev and lvl > prev + 1:
                            issues.append({"file": os.path.relpath(f, base),
                                           "kind": "skipped-level",
                                           "detail": f"h{prev} -> h{lvl}",
                                           "heading": text[:50]})
                        a = _anchor(text)
                        if a in seen:
                            issues.append({"file": os.path.relpath(f, base),
                                           "kind": "duplicate-anchor",
                                           "detail": f"#{a}", "heading": text[:50]})
                        seen[a] = True
                        prev = lvl
                return json.dumps({
                    "status": "ok", "files": len(files), "issues": len(issues),
                    "findings": issues[:100],
                    "note": "Duplicate anchors silently send every link to the "
                            "second heading to the first one instead.",
                }, indent=2)

            if action == "toc":
                out = []
                for f in files:
                    body = _strip_code(open(f, encoding="utf-8", errors="ignore").read())
                    lines = []
                    for hashes, text in HEADING.findall(body):
                        lvl = len(hashes)
                        if lvl == 1:
                            continue
                        clean = re.sub(r"`([^`]*)`", r"\1", text)
                        lines.append("  " * (lvl - 2) + f"- [{clean}](#{_anchor(text)})")
                    if lines:
                        out.append({"file": os.path.relpath(f, base),
                                    "toc": "\n".join(lines)})
                return json.dumps({"status": "ok", "files": len(out),
                                   "tables_of_contents": out[:20]}, indent=2)

            if action == "stats":
                rows = []
                for f in files:
                    raw = open(f, encoding="utf-8", errors="ignore").read()
                    body = _strip_code(raw)
                    hs = HEADING.findall(body)
                    rows.append({
                        "file": os.path.relpath(f, base),
                        "bytes": len(raw.encode()), "lines": raw.count("\n") + 1,
                        "headings": len(hs),
                        "max_depth": max([len(h) for h, _ in hs], default=0),
                        "links": len(LINK.findall(body)),
                        "code_fences": len(FENCE.findall(raw)) // 2,
                    })
                rows.sort(key=lambda r: -r["bytes"])
                return json.dumps({"status": "ok", "files": len(rows),
                                   "total_bytes": sum(r["bytes"] for r in rows),
                                   "documents": rows[:60]}, indent=2)

            return json.dumps({"status": "error",
                               "message": f"unknown action {action!r}",
                               "valid": ["links", "headings", "toc", "stats"]}, indent=2)
        except Exception as e:
            return json.dumps({"status": "error",
                               "message": f"{type(e).__name__}: {e}"}, indent=2)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--tool":
        print(json.dumps(MarkdownMedicAgent().to_tool(), indent=2))
    else:
        raw = a[0] if a else (sys.stdin.read().strip() or "{}")
        print(MarkdownMedicAgent().perform(**json.loads(raw)))
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
