---
name: "rar-rapp-rapp-publish"
description: "Submit any RAPP artifact to its right home. Pass a path to a single .py file, a rapplication directory, or a .zip bundle, and the agent will auto-detect whether it's an agent / rapplication / sense and open the matching [AGENT] / [RAPP] / [SENSE] issue in the right repo. Use this whenever the user wants to publish or contribute something to the RAPP ecosystem and you don't already know which store it belongs in."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/rapp_publish_agent", "rar_sha256": "838117db87ab4909829de672e666504941b99c348d8bd5a9e3eb5a5542c69688", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "0.2.3", "author": "RAPP", "tags": ["publish", "submission", "router", "ecosystem", "store", "registry"]}
---

rapp_publish_agent.py — submit any RAPP artifact to its right home.

A single bare agent that auto-detects whether what you've got is:

  * a bare agent.py        → opens [AGENT] in kody-w/RAR
  * a rapplication bundle  → opens [RAPP]  in kody-w/RAPP_Store
  * a sense file           → opens [SENSE] in kody-w/RAPP_Sense_Store

so the publisher doesn't need to know the topology. Same UX as `git push` —
one command, infrastructure routes the bytes.

Implements step E of kody-w/RAPP_Store#11 (Proposal 0002 — the three-store
ecosystem). Per Constitution Article XXIX, every cross-repo submission goes
through the destination repo's documented [X] issue flow. This agent just
classifies and forwards.

Stdlib only. Reads GH_TOKEN / GITHUB_TOKEN from env for issue creation.
Without one, dry-runs and prints the payload + the URL to file the issue
manually.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "detect: classify the artifact without submitting; submit: classify and open the right [X] issue; spec: print the routing rules.",
      "enum": [
        "detect",
        "submit",
        "spec"
      ],
      "type": "string"
    },
    "dry_run": {
      "description": "If true, classify and print payload without opening an issue.",
      "type": "boolean"
    },
    "path": {
      "description": "Local filesystem path to a .py / dir / .zip.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rapp_publish_agent.py` and embedded as the fenced Python below (sha256 838117db87ab4909…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rapp_publish_agent.py` first:

```bash
python3 rapp_publish_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rapp_publish_agent.py   # or on stdin
python3 rapp_publish_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/rapp_publish_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/rapp_publish_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/rapp_publish_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
# rapp-validator: allow-template-placeholders (this file embeds the
# placeholder string list as constants for local validation)
"""rapp_publish_agent.py — submit any RAPP artifact to its right home.

A single bare agent that auto-detects whether what you've got is:

  * a bare agent.py        → opens [AGENT] in kody-w/RAR
  * a rapplication bundle  → opens [RAPP]  in kody-w/RAPP_Store
  * a sense file           → opens [SENSE] in kody-w/RAPP_Sense_Store

so the publisher doesn't need to know the topology. Same UX as `git push` —
one command, infrastructure routes the bytes.

Implements step E of kody-w/RAPP_Store#11 (Proposal 0002 — the three-store
ecosystem). Per Constitution Article XXIX, every cross-repo submission goes
through the destination repo's documented [X] issue flow. This agent just
classifies and forwards.

Stdlib only. Reads GH_TOKEN / GITHUB_TOKEN from env for issue creation.
Without one, dry-runs and prints the payload + the URL to file the issue
manually.
"""
from __future__ import annotations

import ast
import base64
import hashlib
import io
import json
import os
import re
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent  # local brainstem
except ImportError:  # pragma: no cover
    try:
        from basic_agent import BasicAgent  # type: ignore
    except ImportError:
        from openrappter.agents.basic_agent import BasicAgent  # type: ignore


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/rapp_publish_agent",
    "display_name": "RappPublish",
    "version": "0.2.3",
    "description": (
        "Classifies a RAPP artifact (agent, rapplication, or sense) and opens the matching submission issue in its store repo via the GitHub API."
    ),
    "author": "RAPP",
    "tags": ["publish", "submission", "router", "ecosystem", "store", "registry"],
    "category": "platform",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {"args": {"action": "submit", "path": "/path/to/my_thing"}},
}


# ── Routing constants ─────────────────────────────────────────────────────

DEST = {
    "agent": {
        "repo": "kody-w/RAR",
        "issue_prefix": "[AGENT]",
        "spec": "https://github.com/kody-w/RAR",
    },
    "rapplication": {
        "repo": "kody-w/RAPP_Store",
        "issue_prefix": "[RAPP]",
        "spec": "https://github.com/kody-w/RAPP_Store/blob/main/SPEC.md",
    },
    "sense": {
        "repo": "kody-w/RAPP_Sense_Store",
        "issue_prefix": "[SENSE]",
        "spec": "https://github.com/kody-w/RAPP_Sense_Store/blob/main/SPEC.md",
    },
}

PROPOSAL_URL = (
    "https://github.com/kody-w/RAPP_Store/blob/main/docs/proposals/0002-three-stores.md"
)
CONSTITUTION_XXIX = (
    "https://github.com/kody-w/RAPP/blob/main/CONSTITUTION.md"
    "#article-xxix--use-the-upstreams-front-door"
)


# ── Detection rules (Article XXVII / XXXI mechanical test) ───────────────

SENSE_REQUIRED_EXPORTS = ("name", "delimiter", "response_key", "wrapper_tag", "system_prompt")
ACCEPTED_BASIC_AGENT_IMPORTS = (
    "from agents.basic_agent import BasicAgent",
    "from basic_agent import BasicAgent",
    "from openrappter.agents.basic_agent import BasicAgent",
)


def detect_artifact_type(path: Path) -> tuple[str, str]:
    """Decide what `path` is. Returns (kind, reason).

    kind ∈ {'agent', 'rapplication', 'sense', 'unknown'}.
    """
    p = Path(path)

    # Bundle (directory with manifest.json) → rapplication.
    if p.is_dir() and (p / "manifest.json").is_file():
        try:
            m = json.loads((p / "manifest.json").read_text())
            if m.get("schema") == "rapp-application/1.0":
                return "rapplication", "directory has manifest.json with schema=rapp-application/1.0"
        except json.JSONDecodeError:
            pass

    # .zip → look inside; rapplication if it contains a manifest.json.
    if p.is_file() and p.suffix == ".zip":
        try:
            with zipfile.ZipFile(p) as zf:
                for info in zf.infolist():
                    if info.filename.endswith("manifest.json"):
                        return "rapplication", f"zip contains {info.filename}"
        except zipfile.BadZipFile:
            return "unknown", f"{p.name} is not a valid zip"

    # .py file — could be a bare agent or a sense.
    if p.is_file() and p.suffix == ".py":
        src = p.read_text(encoding="utf-8", errors="replace")
        try:
            tree = ast.parse(src)
        except SyntaxError as e:
            return "unknown", f"{p.name} has syntax errors: {e}"

        # Sense check first — senses don't import BasicAgent and export
        # the 5 module-level strings.
        if not _imports_basic_agent(src):
            module_names = _module_string_names(tree)
            if all(req in module_names for req in SENSE_REQUIRED_EXPORTS):
                return "sense", "exports name/delimiter/response_key/wrapper_tag/system_prompt"

        # Agent check — has a class extending BasicAgent + perform().
        if _imports_basic_agent(src):
            for node in tree.body:
                if isinstance(node, ast.ClassDef) and node.name.endswith("Agent") and node.name != "BasicAgent":
                    bases = {b.id if isinstance(b, ast.Name) else
                             (b.attr if isinstance(b, ast.Attribute) else None)
                             for b in node.bases}
                    if "BasicAgent" in bases:
                        if any(isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == "perform"
                               for n in node.body):
                            return "agent", f"class {node.name}(BasicAgent) with perform()"

    return "unknown", "no manifest.json (rapp), no BasicAgent class (agent), no sense exports"


def _imports_basic_agent(src: str) -> bool:
    return any(imp in src for imp in ACCEPTED_BASIC_AGENT_IMPORTS)


def _module_string_names(tree: ast.Module) -> set[str]:
    """Module-level names that are assigned a string literal."""
    out = set()
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for tgt in node.targets:
                if isinstance(tgt, ast.Name):
                    try:
                        v = ast.literal_eval(node.value)
                        if isinstance(v, str):
                            out.add(tgt.id)
                    except Exception:
                        # Tolerate string concatenation
                        if isinstance(node.value, ast.BinOp) and isinstance(node.value.op, ast.Add):
                            out.add(tgt.id)
    return out


# ── Issue-body construction ──────────────────────────────────────────────

def _extract_manifest_name(src: str) -> str:
    """Pull __manifest__['name'] (e.g., '@rapp/foo') from source for issue title."""
    m = re.search(r'__manifest__\s*=\s*\{[^}]*?"name"\s*:\s*"([^"]+)"', src, re.DOTALL)
    return m.group(1) if m else ""


def _extract_sense_name(src: str) -> str:
    m = re.search(r'^\s*name\s*=\s*"([^"]+)"', src, re.MULTILINE)
    return m.group(1) if m else ""


def _bundle_dir_to_zip(rapp_dir: Path) -> bytes:
    rapp_dir = Path(rapp_dir)
    rid = rapp_dir.name
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(rapp_dir.rglob("*")):
            if p.is_file():
                zf.write(p, f"{rid}/{p.relative_to(rapp_dir).as_posix()}")
    return buf.getvalue()


def _build_agent_issue(src: str, submitter_login: str | None) -> tuple[str, str]:
    name = _extract_manifest_name(src) or "@unknown/agent"
    title = f"[AGENT] {name}"
    body = (
        f"Submission via `@rapp/rapp_publish_agent` (Constitution Article XXIX). "
        f"Auto-detected as a bare agent (BasicAgent subclass with perform). "
        f"Routed to kody-w/RAR per Article XXVII/XXXI.\n\n"
        f"{_attestation_block('agent', submitter_login, src.encode('utf-8'), name)}"
        f"```python\n{src}\n```\n"
    )
    return title, body


def _build_rapp_issue(blob: bytes, manifest: dict, submitter_login: str | None = None) -> tuple[str, str]:
    name = manifest.get("publisher", "@unknown") + "/" + manifest.get("id", "id")
    title = f"[RAPP] {name} v{manifest.get('version', '0.0.0')}"
    sha = hashlib.sha256(blob).hexdigest()
    b64 = base64.b64encode(blob).decode("ascii")
    wrapped = "\n".join(b64[i:i + 76] for i in range(0, len(b64), 76))
    meta = {
        "submission_type": "bundle",
        "id": manifest.get("id"),
        "version": manifest.get("version"),
        "publisher": manifest.get("publisher"),
        "name": manifest.get("name"),
        "category": manifest.get("category"),
        "tags": manifest.get("tags", []),
        "bundle_bytes": len(blob),
        "bundle_sha256": sha,
    }
    body = (
        f"Submission via `@rapp/rapp_publish_agent` (Constitution Article XXIX). "
        f"Auto-detected as a rapplication bundle (manifest.json with "
        f"schema=rapp-application/1.0). Routed to kody-w/RAPP_Store.\n\n"
        f"{_attestation_block('rapplication', submitter_login, blob, name)}"
        f"## Rapplication Submission\n\n"
        f"**Mode:** bundle\n\n"
        f"```json\n{json.dumps(meta, indent=2)}\n```\n\n"
        f"<details><summary>Bundle (base64-encoded zip)</summary>\n\n"
        f"```bundle\n{wrapped}\n```\n"
        f"</details>\n"
    )
    return title, body


def _build_sense_issue(src: str, sense_name: str, submitter_login: str | None) -> tuple[str, str]:
    publisher = f"@{submitter_login}" if submitter_login else "@unknown"
    name = f"{publisher}/{sense_name}"
    title = f"[SENSE] {name}"
    body = (
        f"Submission via `@rapp/rapp_publish_agent` (Constitution Article XXIX). "
        f"Auto-detected as a sense (no BasicAgent import, exports name/delimiter/"
        f"response_key/wrapper_tag/system_prompt). Routed to kody-w/RAPP_Sense_Store.\n\n"
        f"{_attestation_block('sense', submitter_login, src.encode('utf-8'), name)}"
        f"```python\n{src}\n```\n"
    )
    return title, body


# ── Attestation block (poor-man's blockchain — submitter signs by filing) ─

def _attestation_block(kind: str, submitter_login: str | None,
                       content: bytes, claimed_name: str) -> str:
    """Render the ATTESTATION block embedded in every submission issue.

    The block binds three things that anyone can independently verify:

      - submitter — the GitHub login that opened the issue (also recorded
        server-side by GitHub; the receiver workflow MUST verify it
        matches `issue.user.login`).
      - content_sha256 — hash of the raw submission bytes. The receiver
        re-hashes the source on extract; mismatch → reject. Anyone
        auditing later can recompute the hash from the issue body and
        confirm the file at `_first_commit_sha` matches.
      - claimed_name — the publisher/slug the submitter is asking the
        artifact to be registered under. The receiver MUST verify that
        the publisher portion equals `@<submitter_login>` (or appears
        in a verified-brand allowlist — not implemented yet).

    Together, these turn the GitHub issue into a signed ledger entry.
    The submitter's GitHub identity provides authenticity (you can't
    open an issue as someone else without compromising their account);
    the content hash provides integrity; the claimed name provides
    intent. All three are visible in plain text in the issue body."""
    from datetime import datetime, timezone
    sha = hashlib.sha256(content).hexdigest()
    submitter = f"@{submitter_login}" if submitter_login else "@unknown"
    submitted_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return (
        "## Attestation\n\n"
        "```attestation\n"
        f"kind: {kind}\n"
        f"submitter: {submitter}\n"
        f"submitted_at: {submitted_at}\n"
        f"claimed_name: {claimed_name}\n"
        f"content_sha256: {sha}\n"
        f"agent_version: rapp_publish_agent/0.2.0\n"
        "```\n\n"
        "*The receiver workflow verifies that `submitter` matches the "
        "GitHub issue author and that `claimed_name`'s publisher prefix "
        "equals the submitter (or is on the verified-brand allowlist). "
        "Receipt of a validated submission is recorded by promotion to "
        "the registry; the commit graph is the audit log.*\n\n"
    )


# ── HTTP / GH issue API ──────────────────────────────────────────────────

def _http_post_issue(repo: str, payload: dict, token: str) -> dict:
    url = f"https://api.github.com/repos/{repo}/issues"
    data = json.dumps(payload).encode()
    req = urllib.request.Request(url, data=data, method="POST", headers={
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "rapp-publish-agent/0.1",
        "Content-Type": "application/json",
    })
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace") if hasattr(e, "read") else ""
        raise RuntimeError(f"GitHub API HTTP {e.code}: {body}") from e


def _whoami(token: str) -> str | None:
    try:
        req = urllib.request.Request("https://api.github.com/user", headers={
            "Authorization": f"token {token}",
            "Accept": "application/vnd.github+json",
        })
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read()).get("login")
    except Exception:
        return None


# ── BasicAgent entry ──────────────────────────────────────────────────────

class RappPublishAgent(BasicAgent):
    def __init__(self):
        self.name = "RappPublish"
        self.metadata = {
            "name": self.name,
            "description": (
                "Submit any RAPP artifact to its right home. Pass a path to a "
                "single .py file, a rapplication directory, or a .zip bundle, "
                "and the agent will auto-detect whether it's an agent / "
                "rapplication / sense and open the matching [AGENT] / [RAPP] "
                "/ [SENSE] issue in the right repo. Use this whenever the "
                "user wants to publish or contribute something to the RAPP "
                "ecosystem and you don't already know which store it belongs in."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["detect", "submit", "spec"],
                        "description": (
                            "detect: classify the artifact without submitting; "
                            "submit: classify and open the right [X] issue; "
                            "spec: print the routing rules."
                        ),
                    },
                    "path": {
                        "type": "string",
                        "description": "Local filesystem path to a .py / dir / .zip.",
                    },
                    "dry_run": {
                        "type": "boolean",
                        "description": "If true, classify and print payload without opening an issue.",
                    },
                },
                "required": ["action"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        action = kwargs.get("action", "spec")
        try:
            if action == "spec":
                return self._spec()
            if action == "detect":
                return self._detect(kwargs)
            if action == "submit":
                return self._submit(kwargs)
            return json.dumps({"error": f"unknown action: {action}"})
        except Exception as e:
            return json.dumps({"error": str(e)})

    def _spec(self):
        return json.dumps({
            "purpose": (
                "Single submission entry point for the RAPP three-store ecosystem. "
                "Auto-detects artifact type and routes through the destination "
                "repo's [X] issue flow per Article XXIX."
            ),
            "routing": {
                kind: {"repo": d["repo"], "prefix": d["issue_prefix"]}
                for kind, d in DEST.items()
            },
            "detection_rules": {
                "rapplication": "directory or .zip containing manifest.json with schema=rapp-application/1.0",
                "agent": ".py file importing BasicAgent + class *Agent(BasicAgent) with perform()",
                "sense": ".py file with no BasicAgent + module-level name/delimiter/response_key/wrapper_tag/system_prompt strings",
            },
            "constitution": [
                "Article XXVII / XXXI — what artifact goes where",
                "Article XXIX — use each repo's documented submission flow",
            ],
            "proposal": PROPOSAL_URL,
        }, indent=2)

    def _detect(self, kw):
        path = kw.get("path")
        if not path:
            return json.dumps({"error": "path is required"})
        p = Path(path).expanduser().resolve()
        if not p.exists():
            return json.dumps({"error": f"path not found: {p}"})
        kind, reason = detect_artifact_type(p)
        return json.dumps({
            "path": str(p),
            "kind": kind,
            "reason": reason,
            "destination": DEST.get(kind, {}),
        }, indent=2)

    def _submit(self, kw):
        path = kw.get("path")
        dry_run = bool(kw.get("dry_run"))
        if not path:
            return json.dumps({"error": "path is required"})
        p = Path(path).expanduser().resolve()
        if not p.exists():
            return json.dumps({"error": f"path not found: {p}"})
        kind, reason = detect_artifact_type(p)
        if kind == "unknown":
            return json.dumps({
                "error": "could not classify artifact",
                "reason": reason,
                "hint": "see action='spec' for the detection rules",
            })

        token = os.getenv("GH_TOKEN") or os.getenv("GITHUB_TOKEN")
        submitter = _whoami(token) if token else os.getenv("GITHUB_ACTOR")

        if kind == "agent":
            src = p.read_text(encoding="utf-8", errors="replace")
            title, body = _build_agent_issue(src, submitter)
        elif kind == "sense":
            src = p.read_text(encoding="utf-8", errors="replace")
            sense_name = _extract_sense_name(src) or p.stem.replace("_sense", "")
            title, body = _build_sense_issue(src, sense_name, submitter)
        elif kind == "rapplication":
            if p.is_file() and p.suffix == ".zip":
                blob = p.read_bytes()
                # Pull manifest out of the zip for title metadata
                with zipfile.ZipFile(p) as zf:
                    mpath = next((i.filename for i in zf.infolist()
                                  if i.filename.endswith("manifest.json")), None)
                    manifest = json.loads(zf.read(mpath)) if mpath else {}
            else:
                blob = _bundle_dir_to_zip(p)
                manifest = json.loads((p / "manifest.json").read_text())
            title, body = _build_rapp_issue(blob, manifest, submitter)
        else:
            return json.dumps({"error": f"no submission builder for kind={kind}"})

        repo = DEST[kind]["repo"]

        if dry_run or not token:
            return json.dumps({
                "ok": True,
                "dry_run": True,
                "kind": kind,
                "destination_repo": repo,
                "title": title,
                "reason": "dry_run" if dry_run else "no GH_TOKEN/GITHUB_TOKEN in env",
                "manual_url": f"https://github.com/{repo}/issues/new",
                "body_preview": body[:500] + ("..." if len(body) > 500 else ""),
            }, indent=2)

        try:
            resp = _http_post_issue(repo, {"title": title, "body": body}, token)
        except Exception as e:
            return json.dumps({"ok": False, "error": str(e), "kind": kind})
        return json.dumps({
            "ok": True,
            "kind": kind,
            "destination_repo": repo,
            "issue": resp.get("number"),
            "html_url": resp.get("html_url"),
            "title": title,
        }, indent=2)
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
