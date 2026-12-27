---
name: "rar-kody-w-twin-me"
description: "Pack a GENERIC, PII-stripped digital-twin egg of THIS brainstem so others can hatch your twin on their own machine and use it for anything. Call this whenever the user says 'twin me', 'make a twin egg', 'export my twin', or wants to share their twin. It strips ALL workspace memory, projects, customers, and secrets \u2014 only persona (soul + custom agents + calibration baseline) travels \u2014 and REFUSES if any PII would leak."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/twin_me", "rar_sha256": "821f3c97589ab2bd5ab346d36a2458621f39d568f205b9391893308099efabed", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.3", "author": "Kody Wildfeuer", "tags": ["twin", "egg", "twin-me", "pii-strip", "persona", "portable", "federation", "rapp"]}
---

@kody-w/twin_me  —  "twin me"

Pack a GENERIC, PII-stripped digital-twin egg of the current brainstem, hatchable
on anyone else's locally-running brainstem.

Drop this one file into a brainstem's agents/ folder, restart, and the LLM gets a
`TwinMe` tool. Say "twin me" and it emits a portable `.egg` cartridge that carries
ONLY your persona — your soul.md voice, your custom capability agents, the standard
memory pair, and a calibration baseline — with EVERY trace of your workspace data
left behind:

  EXCLUDED wholesale (never enters the egg):
    .brainstem_data/  (the memory corpus — facts, customers, projects)
    conversations/  ·  private/  ·  soul_history/  ·  _versions/
    secrets: .lineage_key · .copilot_token · .copilot_session · .env · voice.zip

  CONTENT-SCANNED (the persona files that DO travel):
    soul.md  ·  rappid.json  ·  agents/*.py

A content PII gate (emails / phones / SSNs / GitHub tokens / secret assignments,
with the canonical allowlist) runs over every file that would travel. If anything
trips, `twin me` REFUSES and tells you exactly where — it never ships a leak
(refusal-is-a-feature, CONSTITUTION Art. XLIV / L). The result is a generic snapshot
of *who you are* that wakes up on another device with NO access to *what you've
worked on*.

The egg is `brainstem-egg/2.1` (repo/ layout) and also declares `scale: twin`, so the
shipped `@kody-w/twin_egg_hatcher` and `@rapp/egg_hatcher` hatch it unchanged into
`~/.rapp/twins/<hash>/`.

CLI:
    python twin_me_agent.py twin-me                  # full generic twin egg of ./ (or $SOUL_PATH dir)
    python twin_me_agent.py twin-me --flavor basic   # persona only (no custom agents)
    python twin_me_agent.py audit                    # scan + report, write nothing
    python twin_me_agent.py hatch --egg twin.egg     # materialize into ~/.rapp/twins/<hash>/

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "twin_me/pack = build the egg; audit = scan + report only; hatch = materialize a received egg; status = list local eggs/twins.",
      "enum": [
        "twin_me",
        "pack",
        "audit",
        "hatch",
        "status"
      ],
      "type": "string"
    },
    "display_name": {
      "description": "Optional display name for the twin.",
      "type": "string"
    },
    "dry_run": {
      "description": "Scan and report without writing the egg.",
      "type": "boolean"
    },
    "egg": {
      "description": "For action=hatch: path to a .egg to materialize.",
      "type": "string"
    },
    "flavor": {
      "description": "basic = persona only (soul + memory agents); full = + your custom agents. Default full.",
      "enum": [
        "basic",
        "full"
      ],
      "type": "string"
    },
    "redact": {
      "description": "If true, auto-redact any PII found instead of refusing. Default false.",
      "type": "boolean"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `twin_me_agent.py` and embedded as the fenced Python below (sha256 821f3c97589ab2bd…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `twin_me_agent.py` first:

```bash
python3 twin_me_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 twin_me_agent.py   # or on stdin
python3 twin_me_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
#!/usr/bin/env python3
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/twin_me_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/twin_me_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/twin_me/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
@kody-w/twin_me  —  "twin me"

Pack a GENERIC, PII-stripped digital-twin egg of the current brainstem, hatchable
on anyone else's locally-running brainstem.

Drop this one file into a brainstem's agents/ folder, restart, and the LLM gets a
`TwinMe` tool. Say "twin me" and it emits a portable `.egg` cartridge that carries
ONLY your persona — your soul.md voice, your custom capability agents, the standard
memory pair, and a calibration baseline — with EVERY trace of your workspace data
left behind:

  EXCLUDED wholesale (never enters the egg):
    .brainstem_data/  (the memory corpus — facts, customers, projects)
    conversations/  ·  private/  ·  soul_history/  ·  _versions/
    secrets: .lineage_key · .copilot_token · .copilot_session · .env · voice.zip

  CONTENT-SCANNED (the persona files that DO travel):
    soul.md  ·  rappid.json  ·  agents/*.py

A content PII gate (emails / phones / SSNs / GitHub tokens / secret assignments,
with the canonical allowlist) runs over every file that would travel. If anything
trips, `twin me` REFUSES and tells you exactly where — it never ships a leak
(refusal-is-a-feature, CONSTITUTION Art. XLIV / L). The result is a generic snapshot
of *who you are* that wakes up on another device with NO access to *what you've
worked on*.

The egg is `brainstem-egg/2.1` (repo/ layout) and also declares `scale: twin`, so the
shipped `@kody-w/twin_egg_hatcher` and `@rapp/egg_hatcher` hatch it unchanged into
`~/.rapp/twins/<hash>/`.

CLI:
    python twin_me_agent.py twin-me                  # full generic twin egg of ./ (or $SOUL_PATH dir)
    python twin_me_agent.py twin-me --flavor basic   # persona only (no custom agents)
    python twin_me_agent.py audit                    # scan + report, write nothing
    python twin_me_agent.py hatch --egg twin.egg     # materialize into ~/.rapp/twins/<hash>/
"""
from __future__ import annotations

import os
import re
import io
import sys
import json
import time
import zipfile
import hashlib
import argparse
import base64
from datetime import datetime, timezone
from pathlib import Path

# BasicAgent resolves in a brainstem (agents.basic_agent), standalone (basic_agent),
# or falls back to a minimal shim for tests / RAR.
try:
    from agents.basic_agent import BasicAgent  # in-brainstem
except Exception:
    try:
        from basic_agent import BasicAgent  # alongside basic_agent.py
    except Exception:
        class BasicAgent:  # minimal fallback
            def __init__(self, name=None, metadata=None):
                if name is not None:
                    self.name = name
                if metadata is not None:
                    self.metadata = metadata

            def perform(self, **kwargs):
                return "Not implemented."

            def to_tool(self):
                return {"type": "function", "function": {
                    "name": getattr(self, "name", "BasicAgent"),
                    "description": getattr(self, "metadata", {}).get("description", ""),
                    "parameters": getattr(self, "metadata", {}).get("parameters", {})}}


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/twin_me",
    "version": "1.0.3",
    "display_name": "TwinMe",
    "description": (
        "Packs a PII-stripped .egg of the current brainstem's persona, custom agents, and calibration baseline, refusing if its content scan finds leaks."),
    "author": "Kody Wildfeuer",
    "tags": ["twin", "egg", "twin-me", "pii-strip", "persona", "portable", "federation", "rapp"],
    "category": "core",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": "twin me",
}

PACKER = "@kody-w/twin_me"
EGG_SCHEMA = "brainstem-egg/2.1"
EGG_SCALE = "twin"
ORIGIN_RAPPID = "rappid:@kody-w/rapp:9a8f0a4b5a710e20f4d819a0f37d2a4c9f113b5e78fb3c29e70b54fff48a38f9"

# ── what NEVER travels ────────────────────────────────────────────────────────
EXCLUDE_DIR_NAMES = {
    ".git", "__pycache__", ".pytest_cache", "venv", ".venv", "node_modules",
    ".brainstem_data", "soul_history", "private", "conversations", "_versions",
}
EXCLUDE_FILE_NAMES = {
    ".lineage_key", ".copilot_token", ".copilot_session", ".env", ".env.local",
    "voice.zip", ".DS_Store", "Thumbs.db",
}
EXCLUDE_SUFFIXES = (".pyc", ".pyo", ".lock", ".tmp")
# Infra kernel agents the host already ships — not persona, don't travel.
KERNEL_INFRA_AGENTS = {"learn_new_agent.py", "swarm_factory_agent.py", "hacker_news_agent.py"}
# Generic, PII-free kernel files we DO ship so a booted twin can import + remember.
ALWAYS_SHIP_AGENTS = {"basic_agent.py", "context_memory_agent.py", "manage_memory_agent.py"}

# ── PII gate (vendored from kody-w/rapp-egg-hub/scripts/pii_gate.py) ───────────
ISO_DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b")
PHONE_RE = re.compile(
    r"(?<!\d)(?:\+1[\s.\-]?)?(?:\(\d{3}\)\s?|\d{3}[\s.\-])\d{3}[\s.\-]\d{4}(?!\d)")
SSN_RE = re.compile(r"(?<!\d)\d{3}-\d{2}-\d{4}(?!\d)")
GH_TOKEN_RE = re.compile(r"\bgh[opsur]_[A-Za-z0-9]{20,}\b")
GH_PAT_RE = re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")
AWS_KEY_RE = re.compile(r"\bAKIA[0-9A-Z]{16}\b")
SECRET_ASSIGN_RE = re.compile(
    r"(?i)\b(api[_-]?key|secret|token|password|passwd|client[_-]?secret|access[_-]?key)\b"
    r"\s*[:=]\s*['\"]?([^\s'\"]{8,})['\"]?")
_SECRET_PLACEHOLDERS = {
    "none", "null", "placeholder", "changeme", "your_key_here", "yourtokenhere",
    "xxx", "xxxx", "...", "example", "redacted", "true", "false", "undefined",
}


def _email_allowed(addr: str) -> bool:
    a = addr.lower()
    if a.startswith("noreply@") or a.startswith("git@github.com"):
        return True
    for frag in ("@rapp", "@microsoft.com", "@example.com", "@example.org",
                 "@users.noreply.github.com"):
        if frag in a:
            return True
    if re.match(r"^[0-9a-f]{16,64}@github\.com$", a):  # rappid anchor
        return True
    return False


def _mask(s: str) -> str:
    s = s.strip()
    if len(s) <= 6:
        return (s[:1] or "?") + "***"
    return s[:3] + "***" + s[-2:]


def scan_text(text: str, location: str) -> list:
    """Return [(location, kind, masked_value), ...] of PII / secret findings."""
    findings = []
    iso_spans = [m.span() for m in ISO_DATE_RE.finditer(text)]

    def _in_iso(span):
        return any(a <= span[0] and span[1] <= b for a, b in iso_spans)

    for m in EMAIL_RE.finditer(text):
        if not _email_allowed(m.group(0)):
            findings.append((location, "email", _mask(m.group(0))))
    for m in PHONE_RE.finditer(text):
        findings.append((location, "phone", _mask(m.group(0))))
    for m in SSN_RE.finditer(text):
        if not _in_iso(m.span()):
            findings.append((location, "ssn", _mask(m.group(0))))
    for rex, kind in ((GH_TOKEN_RE, "github-token"), (GH_PAT_RE, "github-pat"),
                      (AWS_KEY_RE, "aws-key")):
        for m in rex.finditer(text):
            findings.append((location, kind, _mask(m.group(0))))
    for m in SECRET_ASSIGN_RE.finditer(text):
        val = m.group(2)
        low = val.lower()
        if low in _SECRET_PLACEHOLDERS or val.startswith("${") or val.startswith("<"):
            continue
        findings.append((location, "secret:" + m.group(1).lower().replace("-", "_"), _mask(val)))
    return findings


# ── helpers ───────────────────────────────────────────────────────────────────
def _now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _read_text(p: Path):
    try:
        return p.read_text(encoding="utf-8")
    except Exception:
        try:
            return p.read_bytes().decode("utf-8", "replace")
        except Exception:
            return None


def _slugify(name: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", (name or "twin").lower()).strip("-")
    return s or "twin"


def _hash_from_rappid(rappid: str) -> str:
    """Workspace hash from a rappid, across all three rappid grammars. Verbatim, never minted."""
    if not rappid:
        return hashlib.sha256(b"anon").hexdigest()[:32]
    m = re.match(r"^rappid:@[^:]+:([0-9a-fA-F]{16,})$", rappid)  # consolidated
    if m:
        return m.group(1)
    m = re.search(r":([0-9a-fA-F]{32})(?:@|$)", rappid)  # v2-long
    if m:
        return m.group(1)
    cleaned = re.sub(r"[^0-9a-zA-Z]", "", rappid)
    return cleaned[:32] if cleaned else hashlib.sha256(rappid.encode()).hexdigest()[:32]


def _resolve_workspace(kwargs) -> Path:
    ws = kwargs.get("_workspace_dir") or kwargs.get("workspace")
    if ws:
        return Path(ws).expanduser().resolve()
    soul = os.environ.get("SOUL_PATH")
    if soul and Path(soul).exists():
        return Path(soul).expanduser().resolve().parent
    here = Path(__file__).resolve()
    if here.parent.name == "agents":
        return here.parent.parent
    return Path.cwd().resolve()


def _agents_dir(ws: Path) -> Path:
    env = os.environ.get("AGENTS_PATH")
    if env and Path(env).exists():
        return Path(env).expanduser().resolve()
    return ws / "agents"


def _load_rappid(ws: Path, kwargs) -> dict:
    # When a workspace is explicitly chosen (--workspace / test hook), its own
    # rappid.json wins. Otherwise the running organism identity (~/.brainstem) does.
    explicit_ws = bool(kwargs.get("_workspace_dir") or kwargs.get("workspace"))
    home_id = Path.home() / ".brainstem" / "rappid.json"
    candidates = [ws / "rappid.json", home_id] if explicit_ws else [home_id, ws / "rappid.json"]
    src = kwargs.get("_rappid_path")
    if src:
        candidates.insert(0, Path(src).expanduser())
    for c in candidates:
        try:
            if c.exists():
                return json.loads(c.read_text(encoding="utf-8"))
        except Exception:
            continue
    owner = (os.environ.get("GITHUB_USER") or os.environ.get("USER") or "operator").lower()
    owner = re.sub(r"[^a-z0-9]+", "-", owner).strip("-") or "operator"
    # Keyless mint (spec §6.2): Hb("rapp/1:rappid", uuid4) — never a hash of the
    # name (a name-hash address is the cardinal sin the spec exists to end).
    import uuid
    h = hashlib.sha256(b"rapp/1:rappid\n" + uuid.uuid4().bytes).hexdigest()
    return {
        "schema": "rapp/1",
        "rappid": f"rappid:@{owner}/twin:{h}",
        "parent_rappid": ORIGIN_RAPPID,
        "kind": "personal",
        "name": "twin",
        "owner": owner,
        "minted_at": _now(),
        "notes": "Generic twin identity minted by @kody-w/twin_me (no prior rappid found).",
        "_minted_generic": True,
    }


_RAPPID_KEEP_KEYS = (
    "schema", "rappid", "parent_rappid", "kind", "name", "display_name",
    "namespace", "owner", "repo", "host", "born_at", "minted_at",
)


def _sanitize_rappid(rappid_json: dict) -> dict:
    out = {k: rappid_json[k] for k in _RAPPID_KEEP_KEYS if k in rappid_json}
    out.setdefault("schema", "rapp/1")
    return out


def _brainstem_version(ws: Path) -> str:
    for cand in (ws / "VERSION", ws.parent / "VERSION",
                 Path(__file__).resolve().parents[2] / "rapp_brainstem" / "VERSION"):
        try:
            if cand.exists():
                return cand.read_text(encoding="utf-8").strip()
        except Exception:
            continue
    return "unknown"


class TwinMeRefusal(Exception):
    def __init__(self, report: dict):
        super().__init__(report.get("error", "refused"))
        self.report = report


# ── pack ────────────────────────────────────────────────────────────────────
def pack_twin(kwargs) -> dict:
    flavor = (kwargs.get("flavor") or "full").lower()
    if flavor not in ("basic", "full"):
        flavor = "full"
    dry_run = bool(kwargs.get("dry_run"))
    redact = bool(kwargs.get("redact"))

    ws = _resolve_workspace(kwargs)
    rappid_json_raw = _load_rappid(ws, kwargs)
    rappid = rappid_json_raw.get("rappid", "")
    name = rappid_json_raw.get("name") or _slugify(rappid_json_raw.get("display_name") or "twin")
    display_name = kwargs.get("display_name") or rappid_json_raw.get("display_name") or name
    owner = rappid_json_raw.get("owner") or (os.environ.get("GITHUB_USER") or "").lower()

    soul_path = Path(os.environ.get("SOUL_PATH") or (ws / "soul.md"))
    soul = _read_text(soul_path) if soul_path.exists() else None
    if not soul:
        return {"ok": False, "error": f"No soul.md found (looked at {soul_path}). "
                "A twin needs a persona — author soul.md first."}

    # ── select persona files that will travel ──────────────────────────
    travel: dict[str, str] = {}
    travel["repo/soul.md"] = soul
    travel["repo/rappid.json"] = json.dumps(_sanitize_rappid(rappid_json_raw), indent=2) + "\n"

    agents_dir = _agents_dir(ws)
    shipped_agents, excluded_agents = [], []
    if agents_dir.is_dir():
        for p in sorted(agents_dir.glob("*.py")):
            fn = p.name
            if fn in KERNEL_INFRA_AGENTS:
                excluded_agents.append(fn)
                continue
            is_kernel = fn in ALWAYS_SHIP_AGENTS
            if flavor == "basic" and not is_kernel:
                excluded_agents.append(fn)
                continue
            txt = _read_text(p)
            if txt is None:
                continue
            travel[f"repo/agents/{fn}"] = txt
            shipped_agents.append(fn)

    # ── PII gate over everything that will travel ──────────────────────
    findings = []
    for arc, text in list(travel.items()):
        findings.extend(scan_text(text, arc))
    redactions = []
    if findings:
        if redact and not dry_run:
            for arc, _text in list(travel.items()):
                t = travel[arc]
                for _loc, kind, masked in [f for f in findings if f[0] == arc]:
                    redactions.append({"file": arc, "kind": kind, "masked": masked})
                # redact by re-scanning and replacing concrete matches
                t = _redact_text(t)
                travel[arc] = t
            findings = []  # cleaned
        elif not dry_run:
            raise TwinMeRefusal({
                "ok": False,
                "refused": True,
                "error": "PII gate tripped — refusing to pack a leaky twin.",
                "findings": [{"file": f[0], "kind": f[1], "masked": f[2]} for f in findings],
                "remedy": ("Clean these from the persona files (soul.md / rappid.json / your "
                           "agents) and re-run, or pass redact=true to auto-redact. The egg "
                           "was NOT written."),
            })

    # ── calibration baseline + human manifest ──────────────────────────
    soul_sha = hashlib.sha256(travel["repo/soul.md"].encode("utf-8")).hexdigest()
    baseline = {
        "schema": "rapp-twin-baseline/1.0",
        "rappid": rappid,
        "flavor": flavor,
        "soul_sha256": soul_sha,
        "shipped_agents": shipped_agents,
        "packed_at": _now(),
        "packed_by": PACKER,
        "note": ("Baseline fingerprint of this twin at pack time. A hatched twin can compare "
                 "its running soul/agents against this to detect drift ('not at baseline') and "
                 "report back to the source twin over rapp-twin-chat/1.0."),
    }
    travel["repo/baseline.json"] = json.dumps(baseline, indent=2) + "\n"
    travel["repo/MANIFEST.md"] = _human_manifest(display_name, flavor, rappid, shipped_agents)

    # ── count what was stripped (for transparency) ─────────────────────
    stripped = _count_stripped(ws)
    stripped["agents_excluded"] = excluded_agents

    manifest = {
        "schema": EGG_SCHEMA,
        "type": "twin",
        "scale": EGG_SCALE,
        "rapp_egg_version": "2.0",
        "flavor": flavor,
        "generic": True,
        "pii_stripped": True,
        "bundled_repo": True,
        "bundled_state": False,
        "exported_at": _now(),
        "exported_by": PACKER,
        "source": {
            "rappid": rappid,
            "parent_rappid": rappid_json_raw.get("parent_rappid") or ORIGIN_RAPPID,
            "name": name,
        },
        "brainstem": {"version": _brainstem_version(ws)},
        "repo_file_count": len(travel),
        "soul_sha256": soul_sha,
        "stripped": stripped,
        "redactions": redactions,
        "implements": ["CONSTITUTION Art. XLIV (refusal-is-a-feature)",
                       "rapp-egg-hub SPEC §12 (no PII / secrets)"],
    }

    # ── build the egg ──────────────────────────────────────────────────
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("manifest.json", json.dumps(manifest, indent=2) + "\n")
        for arc, text in sorted(travel.items()):
            z.writestr(arc, text)
    blob = buf.getvalue()
    sha = hashlib.sha256(blob).hexdigest()

    plan = {
        "ok": True,
        "action": "audit" if dry_run else "twin_me",
        "flavor": flavor,
        "rappid": rappid,
        "display_name": display_name,
        "would_ship": sorted(travel.keys()),
        "stripped": stripped,
        "pii_findings": [{"file": f[0], "kind": f[1], "masked": f[2]} for f in findings],
        "egg_sha256": sha,
        "egg_size_bytes": len(blob),
    }
    if dry_run:
        plan["note"] = "Dry run / audit — nothing written. Persona is clean and ready to pack." \
            if not findings else "Dry run — PII findings above would cause a real pack to refuse."
        return plan

    # ── write egg + sidecar + html ─────────────────────────────────────
    out = kwargs.get("out")
    if out:
        egg_path = Path(out).expanduser().resolve()
    else:
        egg_path = Path.home() / ".rapp" / "eggs" / f"{_slugify(name)}-{flavor}-generic.egg"
    egg_path.parent.mkdir(parents=True, exist_ok=True)
    egg_path.write_bytes(blob)

    sidecar = _build_sidecar(slug=_slugify(name), rappid=rappid, name=name,
                             display_name=display_name, owner=owner,
                             kind=rappid_json_raw.get("kind") or "personal",
                             flavor=flavor, sha=sha, size=len(blob),
                             parent_rappid=rappid_json_raw.get("parent_rappid") or ORIGIN_RAPPID,
                             parent_repo=rappid_json_raw.get("repo"))
    sidecar_path = egg_path.with_suffix(".json")
    sidecar_path.write_text(json.dumps(sidecar, indent=2) + "\n", encoding="utf-8")

    html_path = egg_path.with_suffix(".html")
    html_path.write_text(_build_html(display_name, flavor, rappid, blob, sha), encoding="utf-8")

    return {
        "ok": True,
        "action": "twin_me",
        "flavor": flavor,
        "rappid": rappid,
        "display_name": display_name,
        "egg_path": str(egg_path),
        "egg_sha256": sha,
        "egg_size_bytes": len(blob),
        "sidecar_path": str(sidecar_path),
        "html_path": str(html_path),
        "shipped": sorted(travel.keys()),
        "stripped": stripped,
        "pii_stripped": True,
        "next": [
            "Share the .egg (AirDrop / link / USB).",
            f"On another brainstem: HatchTwinEgg(action='hatch', egg='{egg_path.name}')",
            "Or: python twin_egg_hatcher_agent.py hatch --egg <file>",
            "Then: Twin(action='boot', rappid_uuid='<rappid>') and Twin(action='chat', ...).",
        ],
    }


def _redact_text(text: str) -> str:
    out = text
    for rex in (EMAIL_RE,):
        out = rex.sub(lambda m: "[REDACTED-EMAIL]" if not _email_allowed(m.group(0)) else m.group(0), out)
    out = PHONE_RE.sub("[REDACTED-PHONE]", out)
    out = SSN_RE.sub("[REDACTED-SSN]", out)
    out = GH_TOKEN_RE.sub("[REDACTED-TOKEN]", out)
    out = GH_PAT_RE.sub("[REDACTED-TOKEN]", out)
    out = AWS_KEY_RE.sub("[REDACTED-KEY]", out)

    def _sec(m):
        val = m.group(2)
        if val.lower() in _SECRET_PLACEHOLDERS or val.startswith("${") or val.startswith("<"):
            return m.group(0)
        return m.group(0).replace(val, "[REDACTED-SECRET]")
    out = SECRET_ASSIGN_RE.sub(_sec, out)
    return out


def _count_stripped(ws: Path) -> dict:
    memory_files = conversation_files = secret_files = 0
    data_dirs = [ws / ".brainstem_data", ws / "utils" / ".brainstem_data"]
    for d in data_dirs:
        if d.is_dir():
            for p in d.rglob("*"):
                if p.is_file():
                    if "conversation" in str(p).lower():
                        conversation_files += 1
                    elif p.suffix == ".json":
                        memory_files += 1
    for fn in EXCLUDE_FILE_NAMES:
        if (ws / fn).exists():
            secret_files += 1
    return {"memory_files": memory_files, "conversation_files": conversation_files,
            "secret_files": secret_files}


def _human_manifest(display_name, flavor, rappid, agents) -> str:
    lines = [
        f"# {display_name} — generic twin ({flavor})",
        "",
        "This is a **generic, PII-stripped** digital twin. It carries persona only:",
        "soul.md (voice + working style), a calibration baseline, and the agents listed",
        "below. It has **no access** to the source workspace's memory, projects,",
        "customers, or secrets — those were stripped at pack time.",
        "",
        f"- rappid: `{rappid}`",
        f"- flavor: {flavor}",
        f"- packed_by: {PACKER}",
        "",
        "## Agents shipped",
    ]
    lines += [f"- {a}" for a in (agents or ["(persona only)"])]
    lines += [
        "",
        "## Hatch",
        "```",
        "HatchTwinEgg(action='hatch', egg='<this>.egg')",
        "Twin(action='boot', rappid_uuid='<rappid>')",
        "Twin(action='chat', rappid_uuid='<rappid>', message='hello')",
        "```",
        "",
    ]
    return "\n".join(lines)


def _build_sidecar(*, slug, rappid, name, display_name, owner, kind, flavor, sha, size,
                   parent_rappid, parent_repo) -> dict:
    sc = {
        "schema": "rapp-egg-hub-entry/2.0",
        "slug": slug,
        "rappid": rappid,
        "name": name,
        "display_name": display_name,
        "kind": kind,
        "description": (f"Generic, PII-stripped digital twin of {display_name} ({flavor} flavor). "
                        "Persona, voice, and custom agents only — no memory, projects, customers, "
                        "or secrets travel. Packed by @kody-w/twin_me; hatch on any local brainstem."),
        "tags": ["twin", "generic", "pii-stripped", "persona", "portable", flavor],
        "egg_schema": EGG_SCHEMA,
        "size_bytes": size,
        "sha256": sha,
        "packed_by": ("@" + owner) if owner else PACKER,
        "packed_at": _now(),
        "egg_path": f"eggs/{slug}.egg",
        "raw_url": f"https://raw.githubusercontent.com/kody-w/rapp-egg-hub/main/eggs/{slug}.egg",
        "lineage": {"parent_rappid": parent_rappid, "parent_repo": parent_repo},
        "pii_stripped": True,
        "generic": True,
        "flavor": flavor,
    }
    if owner:
        sc["github"] = f"https://github.com/{owner}"
    return sc


def _build_html(display_name, flavor, rappid, blob, sha) -> str:
    b64 = base64.b64encode(blob).decode("ascii")
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{display_name} — generic twin</title>
<style>
 body{{margin:0;background:#0d1117;color:#e6edf3;font:16px/1.6 -apple-system,Segoe UI,sans-serif;display:flex;min-height:100vh;align-items:center;justify-content:center}}
 .card{{max-width:560px;padding:32px;border:1px solid #30363d;border-radius:16px;background:#161b22}}
 h1{{margin:0 0 4px;font-size:22px}} .k{{color:#8b949e;font-size:13px;word-break:break-all}}
 .b{{display:inline-block;margin:6px 6px 0 0;padding:2px 10px;border-radius:999px;background:#1f6feb22;color:#58a6ff;font-size:12px}}
 a.dl{{display:inline-block;margin-top:20px;padding:12px 18px;border-radius:10px;background:#238636;color:#fff;text-decoration:none;font-weight:600}}
 p{{color:#c9d1d9}}
</style></head><body><div class="card">
<h1>🧬 {display_name}</h1>
<div><span class="b">generic twin</span><span class="b">{flavor}</span><span class="b">PII-stripped</span></div>
<p>A generic snapshot of a person's persona — voice, working style, custom agents.
No memory, projects, customers, or secrets travel. Hatch it on your own locally-running
brainstem to summon this twin for assistance.</p>
<div class="k">rappid: {rappid}</div>
<div class="k">sha256: {sha}</div>
<a class="dl" href="data:application/octet-stream;base64,{b64}" download="{_slugify(display_name)}.egg">⬇ Download .egg</a>
<p class="k" style="margin-top:18px">Hatch: <code>HatchTwinEgg(action='hatch', egg='&lt;file&gt;.egg')</code></p>
</div></body></html>
"""


# ── hatch (self-contained; mirrors @kody-w/twin_egg_hatcher) ────────────────────
def hatch(kwargs) -> dict:
    egg = kwargs.get("egg") or kwargs.get("egg_path")
    if not egg:
        return {"ok": False, "error": "hatch requires egg=<path to .egg>"}
    egg_path = Path(egg).expanduser().resolve()
    if not egg_path.exists():
        return {"ok": False, "error": f"egg not found: {egg_path}"}
    blob = egg_path.read_bytes()
    z = zipfile.ZipFile(io.BytesIO(blob))
    names = set(z.namelist())
    manifest = {}
    for cand in ("manifest.json", "repo/manifest.json"):
        if cand in names:
            try:
                manifest = json.loads(z.read(cand).decode("utf-8"))
            except Exception:
                manifest = {}
            break

    # repo/ prefix per brainstem-egg/2.1, with flat fallback
    prefix = "repo/" if any(n.startswith("repo/") for n in names) else ""
    rappid_arc = prefix + "rappid.json"
    if rappid_arc not in names:
        return {"ok": False, "error": "egg has no rappid.json — not a twin egg"}
    rappid_json = json.loads(z.read(rappid_arc).decode("utf-8"))
    rappid = rappid_json.get("rappid", "")
    h = _hash_from_rappid(rappid)

    dest_root = kwargs.get("_dest_root") or (Path.home() / ".rapp" / "twins")
    dest = Path(dest_root).expanduser() / h
    already = (dest / "rappid.json").exists()
    (dest / "agents").mkdir(parents=True, exist_ok=True)
    (dest / ".brainstem_data").mkdir(parents=True, exist_ok=True)

    written = []
    for n in names:
        if prefix and not n.startswith(prefix):
            continue
        rel = n[len(prefix):] if prefix else n
        if not rel or rel.endswith("/") or rel == "manifest.json":
            continue
        target = dest / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(z.read(n))
        written.append(rel)

    receipt = {
        "schema": "rapp-hatch-receipt/1.0",
        "hatched_by": PACKER,
        "rappid": rappid,
        "manifest": manifest,
        "hatched_at": _now(),
        "workspace": str(dest),
        "files": sorted(written),
        "re_hatched": already,
        "generic": bool(manifest.get("generic")),
        "pii_stripped": bool(manifest.get("pii_stripped")),
    }
    (dest / "HATCH_RECEIPT.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")

    return {
        "ok": True,
        "action": "hatch",
        "rappid": rappid,
        "workspace": str(dest),
        "files_written": sorted(written),
        "re_hatched": already,
        "next": [f"Twin(action='boot', rappid_uuid='{rappid}')",
                 f"Twin(action='chat', rappid_uuid='{rappid}', message='hello')"],
    }


def status(kwargs) -> dict:
    eggs_dir = Path(kwargs.get("_eggs_dir") or (Path.home() / ".rapp" / "eggs"))
    twins_dir = Path(kwargs.get("_dest_root") or (Path.home() / ".rapp" / "twins"))
    eggs = sorted(p.name for p in eggs_dir.glob("*.egg")) if eggs_dir.is_dir() else []
    twins = sorted(p.name for p in twins_dir.iterdir() if p.is_dir()) if twins_dir.is_dir() else []
    return {"ok": True, "action": "status", "packer": PACKER, "egg_schema": EGG_SCHEMA,
            "local_eggs": eggs, "hatched_twins": twins}


# ── agent ─────────────────────────────────────────────────────────────────────
class TwinMeAgent(BasicAgent):
    def __init__(self):
        self.name = "TwinMe"
        self.metadata = {
            "name": self.name,
            "description": (
                "Pack a GENERIC, PII-stripped digital-twin egg of THIS brainstem so others can "
                "hatch your twin on their own machine and use it for anything. Call this whenever "
                "the user says 'twin me', 'make a twin egg', 'export my twin', or wants to share "
                "their twin. It strips ALL workspace memory, projects, customers, and secrets — "
                "only persona (soul + custom agents + calibration baseline) travels — and REFUSES "
                "if any PII would leak."),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string",
                               "enum": ["twin_me", "pack", "audit", "hatch", "status"],
                               "description": "twin_me/pack = build the egg; audit = scan + report only; "
                                              "hatch = materialize a received egg; status = list local eggs/twins."},
                    "flavor": {"type": "string", "enum": ["basic", "full"],
                               "description": "basic = persona only (soul + memory agents); "
                                              "full = + your custom agents. Default full."},
                    "display_name": {"type": "string", "description": "Optional display name for the twin."},
                    "egg": {"type": "string", "description": "For action=hatch: path to a .egg to materialize."},
                    "redact": {"type": "boolean",
                               "description": "If true, auto-redact any PII found instead of refusing. Default false."},
                    "dry_run": {"type": "boolean", "description": "Scan and report without writing the egg."},
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        action = (kwargs.get("action") or "twin_me").lower().replace("-", "_")
        try:
            if action in ("twin_me", "pack"):
                return json.dumps(pack_twin(kwargs), indent=2)
            if action == "audit":
                kwargs = dict(kwargs)
                kwargs["dry_run"] = True
                return json.dumps(pack_twin(kwargs), indent=2)
            if action == "hatch":
                return json.dumps(hatch(kwargs), indent=2)
            if action == "status":
                return json.dumps(status(kwargs), indent=2)
            return json.dumps({"ok": False, "error": f"unknown action '{action}'",
                               "actions": ["twin_me", "audit", "hatch", "status"]}, indent=2)
        except TwinMeRefusal as r:
            return json.dumps(r.report, indent=2)
        except Exception as e:  # never crash the brainstem turn
            return json.dumps({"ok": False, "error": str(e), "action": action}, indent=2)


# ── CLI ───────────────────────────────────────────────────────────────────────
def _main(argv=None):
    ap = argparse.ArgumentParser(prog="twin_me", description="Pack/audit/hatch a generic PII-stripped twin egg.")
    sub = ap.add_subparsers(dest="cmd")
    for cmd in ("twin-me", "pack", "audit"):
        sp = sub.add_parser(cmd)
        sp.add_argument("--flavor", choices=["basic", "full"], default="full")
        sp.add_argument("--workspace", default=None)
        sp.add_argument("--out", default=None)
        sp.add_argument("--display-name", default=None)
        sp.add_argument("--redact", action="store_true")
    hp = sub.add_parser("hatch")
    hp.add_argument("--egg", required=True)
    hp.add_argument("--dest", default=None)
    sub.add_parser("status")
    args = ap.parse_args(argv)

    agent = TwinMeAgent()
    if args.cmd in ("twin-me", "pack", "audit"):
        out = agent.perform(action="audit" if args.cmd == "audit" else "twin_me",
                            flavor=args.flavor, workspace=args.workspace, out=args.out,
                            display_name=args.display_name, redact=args.redact)
    elif args.cmd == "hatch":
        out = agent.perform(action="hatch", egg=args.egg, _dest_root=args.dest)
    elif args.cmd == "status":
        out = agent.perform(action="status")
    else:
        ap.print_help()
        return 0
    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(_main())
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
