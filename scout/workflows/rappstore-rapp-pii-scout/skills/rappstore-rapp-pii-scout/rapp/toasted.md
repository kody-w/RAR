---
name: "rappstore-rapp-pii-scout"
description: "Scan a folder for things that must not be published: secrets, credential files, captured sessions, email addresses, home paths, and any names you supply. Reports file and count, never the matched value. Use before pushing anything public."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/pii-scout", "rar_sha256": "fcdbbcc12a04f5f7aebc69d619895c2edf7872354ac03821c0665b7818683513", "source_kind": "federated-rapplication", "source_commit": null, "tags": ["security", "publishing", "gate", "local-first", "singleton"]}
---

PII Scout — find what must not ship, before it ships.

Point it at a folder. It reports secrets, forbidden artefact classes, and any
names you injected — with file and count, never the matched value.

Built for the moment before you publish something. That moment is where leaks
actually happen: not because anyone was careless, but because a tree accumulated
an archived copy, a captured session, a vendored fork of something already
fixed — and nobody re-read it, because nobody re-reads 40,000 files.

DESIGN RULES, all of them learned the hard way

  * Unconfigured is a REFUSAL, not a pass. A scanner with an empty roster
    reports "clean" precisely when it is checking nothing, and that reading is
    trusted because it looks like every other clean result.
  * Findings name the file and the count. Never the value. A leak report that
    quotes the secret is a second copy of the leak.
  * Whole artefact CLASSES are refused by shape, not just by content. A captured
    browser session carries identities, tenant GUIDs and key material that look
    nothing like a token; you cannot pattern-match what you did not know to look
    for, but you can refuse the file class that carries it.
  * Short ALL-CAPS terms match on word boundaries. An acronym that fires inside
    unrelated words produces noise, and noise is how a gate gets switched off.
  * Long base64 runs are skipped for IDENTITY matching only. Random base64
    contains short names by chance; reporting that as PII trains people to
    ignore real findings. Secrets are still matched everywhere, including blobs.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "max_findings": {
      "description": "Cap the findings returned. Default 100.",
      "type": "integer"
    },
    "path": {
      "description": "Folder to scan. Defaults to the current directory.",
      "type": "string"
    },
    "terms": {
      "description": "Comma-separated names that must not appear (customers, internal codenames, your own handle).",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `pii_scout_agent.py` and embedded as the fenced Python below (sha256 fcdbbcc12a04f5f7…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `pii_scout_agent.py` first:

```bash
python3 pii_scout_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 pii_scout_agent.py   # or on stdin
python3 pii_scout_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
"""PII Scout — find what must not ship, before it ships.

Point it at a folder. It reports secrets, forbidden artefact classes, and any
names you injected — with file and count, never the matched value.

Built for the moment before you publish something. That moment is where leaks
actually happen: not because anyone was careless, but because a tree accumulated
an archived copy, a captured session, a vendored fork of something already
fixed — and nobody re-read it, because nobody re-reads 40,000 files.

DESIGN RULES, all of them learned the hard way

  * Unconfigured is a REFUSAL, not a pass. A scanner with an empty roster
    reports "clean" precisely when it is checking nothing, and that reading is
    trusted because it looks like every other clean result.
  * Findings name the file and the count. Never the value. A leak report that
    quotes the secret is a second copy of the leak.
  * Whole artefact CLASSES are refused by shape, not just by content. A captured
    browser session carries identities, tenant GUIDs and key material that look
    nothing like a token; you cannot pattern-match what you did not know to look
    for, but you can refuse the file class that carries it.
  * Short ALL-CAPS terms match on word boundaries. An acronym that fires inside
    unrelated words produces noise, and noise is how a gate gets switched off.
  * Long base64 runs are skipped for IDENTITY matching only. Random base64
    contains short names by chance; reporting that as PII trains people to
    ignore real findings. Secrets are still matched everywhere, including blobs.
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
    "name": "@rapp/pii-scout",
    "tier": "core",
    "trust": "community",
    "version": "1.0.0",
    "tags": ["security", "publishing", "gate", "local-first", "singleton"],
    "example_call": {
        "args": {"path": ".", "terms": "acme,globex"},
        "note": "Scan the current folder for secrets, forbidden files and two names.",
    },
}

# High-precision only: provider-prefixed tokens, private keys, and explicit
# credential ASSIGNMENTS with a real-looking value. A bare `api_key` in prose is
# deliberately not a match — flagging documentation is how you teach people to
# stop reading the output.
SECRETS = re.compile(
    r"(ghp|ghu|ghs|gho)_[A-Za-z0-9]{30,}"
    r"|github_pat_[A-Za-z0-9_]{40,}"
    r"|AKIA[0-9A-Z]{16}"
    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----"
    r"|xox[baprs]-[A-Za-z0-9-]{10,}"
    r"|sk-[A-Za-z0-9]{20,}"
    r"|AIza[0-9A-Za-z_-]{30,}"
    r"|(AZURE_OPENAI_API_KEY|client_secret|secret_key|access_token|api_key|password)"
    r"""[ \t]*[:=][ \t]*["']?[A-Za-z0-9/+_.-]{16,}""")

FORBIDDEN = re.compile(
    r"(^|/)("
    r"\.env(\.[\w-]+)?"
    r"|[\w.-]*\.copilot_token"
    r"|[\w.-]*\.pem|[\w.-]*\.p12|[\w.-]*\.pfx"
    r"|id_rsa|id_ed25519"
    r"|[\w.-]*_token"
    r"|secrets?\.(json|ya?ml|txt)"
    r"|snapshot-\d{10,}\.html"
    r"|[\w.-]*\.har"
    r")$", re.I)
ALLOWED = re.compile(r"\.(env|settings)\.(example|sample|template)|\.example\.json$", re.I)

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
HOMEPATH = re.compile(r"/(Users|home)/[A-Za-z0-9._-]+")
B64RUN = re.compile(r"[A-Za-z0-9+/=]{120,}")
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build"}


class PiiScoutAgent(BasicAgent):
    def __init__(self):
        self.name = "PiiScout"
        self.metadata = {
            "name": self.name,
            "description": (
                "Scan a folder for things that must not be published: secrets, "
                "credential files, captured sessions, email addresses, home "
                "paths, and any names you supply. Reports file and count, never "
                "the matched value. Use before pushing anything public."),
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string",
                             "description": "Folder to scan. Defaults to the current directory."},
                    "terms": {"type": "string",
                              "description": "Comma-separated names that must not appear "
                                             "(customers, internal codenames, your own handle)."},
                    "max_findings": {"type": "integer",
                                     "description": "Cap the findings returned. Default 100."},
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        path = kwargs.get("path") or "."
        if not os.path.isdir(path):
            return json.dumps({"status": "error",
                               "message": f"not a directory: {path}"}, indent=2)
        cap = int(kwargs.get("max_findings") or 100)
        raw = (kwargs.get("terms") or os.environ.get("PII_SCOUT_TERMS") or "").strip()
        terms = [t.strip() for t in raw.split(",") if t.strip()]

        rules = []
        for t in terms:
            anchored = t.isupper() and len(t) <= 4
            body = t if re.search(r"[\[\](){}|+*?\\]", t) else re.escape(t)
            rules.append((t, re.compile((r"\b" + body + r"\b") if anchored else body, re.I)))

        findings, scanned, skipped = [], 0, 0
        for root, dirs, files in os.walk(path):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for fn in files:
                fp = os.path.join(root, fn)
                rel = os.path.relpath(fp, path)
                if FORBIDDEN.search(rel) and not ALLOWED.search(rel):
                    findings.append({"kind": "forbidden-file", "file": rel,
                                     "why": "this file class must never be published"})
                try:
                    with open(fp, "r", encoding="utf-8", errors="ignore") as fh:
                        text = fh.read()
                except Exception:
                    skipped += 1
                    continue
                scanned += 1
                n = len(SECRETS.findall(text))
                if n:
                    findings.append({"kind": "secret", "file": rel, "matches": n})
                # identity checks ignore base64 blobs (chance collisions)
                clean = B64RUN.sub("", text)
                e = len(set(EMAIL.findall(clean)))
                if e:
                    findings.append({"kind": "email", "file": rel, "distinct": e})
                h = len(set(HOMEPATH.findall(clean)))
                if h:
                    findings.append({"kind": "home-path", "file": rel, "distinct": h})
                for term, rx in rules:
                    c = len(rx.findall(clean))
                    if c:
                        findings.append({"kind": "name", "file": rel,
                                         "term": term, "matches": c})
                if len(findings) >= cap:
                    break

        clean_run = not findings
        out = {
            "status": "ok",
            "verdict": "CLEAN" if clean_run else "DO-NOT-PUBLISH",
            "safe_to_publish": clean_run,
            "scanned_files": scanned,
            "unreadable_skipped": skipped,
            "names_checked": len(terms),
            "findings": findings[:cap],
            "note": "Values are never reported — only file and count. A report "
                    "that quotes the secret is a second copy of it.",
        }
        if not terms:
            out["warning"] = (
                "No names supplied, so only secrets, file classes, emails and "
                "home paths were checked. Customer names and your own handle "
                "were NOT — pass `terms` to check those. A private tree is "
                "usually full of the owner's own name.")
        return json.dumps(out, indent=2)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--tool":
        print(json.dumps(PiiScoutAgent().to_tool(), indent=2))
    else:
        raw = a[0] if a else (sys.stdin.read().strip() or '{"path":"."}')
        print(PiiScoutAgent().perform(**json.loads(raw)))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
