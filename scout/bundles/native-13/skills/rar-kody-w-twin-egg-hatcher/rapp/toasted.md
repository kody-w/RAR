---
name: "rar-kody-w-twin-egg-hatcher"
description: "Hatch a twin from any source \u2014 a local .egg file, a public/private GitHub twin repo (e.g. 'kody-w/heimdall'), or the current directory if it contains a rappid.json.  Materializes ~/.rapp/twins/<hash>/ so the global brainstem's Twin agent can boot and chat with it."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/twin_egg_hatcher", "rar_sha256": "b387ad727b7f5fc3d0f753bcdb3fb52d176b89f29809165a83d19a67b8399fc3", "source_kind": "rar-agent", "source_commit": "83093c4c798a24eba936bf58cb93850cae7e71e5", "version": "1.1.1", "author": "Kody Wildfeuer", "tags": ["twin", "egg", "hatcher", "organism", "federation", "single-file", "rapp"]}
---

twin_egg_hatcher_agent.py — generic single-file twin egg hatcher.

One hatcher.  Any twin.

The hatcher carries no twin-specific identity.  It loads identity from
one of three sources, in priority order:

1. **`--egg PATH`** — a fully exported `.egg` file (zip).  Use this for
   private twins or air-gapped installs.
2. **`--source REPO`** — a public twin repo (e.g. `kody-w/heimdall`).
   The hatcher fetches `rappid.json`, `soul.md`, and any `agents/*.py`
   via raw GitHub.  For private repos, set `GH_TOKEN`.
3. **cwd auto-detect** (default) — if the current directory contains
   `rappid.json`, treat it as the twin's source.  Works after a plain
   `gh repo clone <twin-repo>`.

The workspace lands at `~/.rapp/twins/<hash>/`.  The global brainstem's
built-in `Twin` agent (https://github.com/kody-w/rapp-installer) reaches
every workspace under that folder — boot, chat, list — so any twin
hatched by this tool becomes addressable through the parent immediately.

Two ways to invoke
------------------

1) **Drop-in portable agent.**  Copy this file into the global brainstem's
   agents folder.  It exposes a `HatchTwinEgg` tool with actions
   `hatch / rollback / status / list_twins`.

       cp twin_egg_hatcher_agent.py ~/.brainstem/src/rapp_brainstem/agents/

2) **Standalone CLI.**  Just run it.

       # auto-detect from a cloned twin repo
       gh repo clone kody-w/heimdall && cd heimdall
       python twin_egg_hatcher_agent.py hatch

       # explicit source (public twin)
       python twin_egg_hatcher_agent.py hatch --source kody-w/heimdall

       # private twin via local .egg
       python twin_egg_hatcher_agent.py hatch --egg ~/Downloads/botsinblazers.egg

       python twin_egg_hatcher_agent.py status
       python twin_egg_hatcher_agent.py list-twins
       python twin_egg_hatcher_agent.py rollback --rappid <rappid>

Modes
-----

`mode=twin` (default) keeps the global brainstem pristine — the egg is
unpacked into `~/.rapp/twins/<hash>/` and federates back through the
parent brainstem's built-in `Twin` agent.

`mode=global` is opt-in: unpacks the egg's brainstem-extension files
(organs, senses) onto `$BRAINSTEM_HOME/src/rapp_brainstem/`.  Backed up
+ reversible.

Environment overrides
---------------------

    BRAINSTEM_HOME       defaults to ~/.brainstem
    RAPP_HOME            defaults to ~/.rapp                  (twin estate root)
    TWIN_EGG_HOME        defaults to ~/.twin-egg              (backups, marker)
    GH_TOKEN             optional — needed for private --source repos

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "What to do.  Defaults to 'status'.",
      "enum": [
        "hatch",
        "rollback",
        "status",
        "list_twins"
      ],
      "type": "string"
    },
    "description": {
      "description": "Optional human description recorded in the twin's rappid.json.",
      "type": "string"
    },
    "egg": {
      "description": "Path to a .egg file (zip).  Used for private/air-gapped twins.",
      "type": "string"
    },
    "mode": {
      "description": "Where to hatch.  'twin' (default) = local workspace; 'global' = extend kernel.",
      "enum": [
        "twin",
        "global"
      ],
      "type": "string"
    },
    "name": {
      "description": "Optional alias to record alongside the source's rappid.json (does not change rappid).",
      "type": "string"
    },
    "rappid": {
      "description": "For action='rollback', the rappid of the twin to un-hatch (default: cwd auto-detect).",
      "type": "string"
    },
    "source": {
      "description": "owner/repo or github URL (e.g. 'kody-w/heimdall').  Set GH_TOKEN for private repos.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `twin_egg_hatcher_agent.py` and embedded as the fenced Python below (sha256 b387ad727b7f5fc3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `twin_egg_hatcher_agent.py` first:

```bash
python3 twin_egg_hatcher_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 twin_egg_hatcher_agent.py   # or on stdin
python3 twin_egg_hatcher_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/twin_egg_hatcher_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/twin_egg_hatcher_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/twin_egg_hatcher/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""twin_egg_hatcher_agent.py — generic single-file twin egg hatcher.

One hatcher.  Any twin.

The hatcher carries no twin-specific identity.  It loads identity from
one of three sources, in priority order:

1. **`--egg PATH`** — a fully exported `.egg` file (zip).  Use this for
   private twins or air-gapped installs.
2. **`--source REPO`** — a public twin repo (e.g. `kody-w/heimdall`).
   The hatcher fetches `rappid.json`, `soul.md`, and any `agents/*.py`
   via raw GitHub.  For private repos, set `GH_TOKEN`.
3. **cwd auto-detect** (default) — if the current directory contains
   `rappid.json`, treat it as the twin's source.  Works after a plain
   `gh repo clone <twin-repo>`.

The workspace lands at `~/.rapp/twins/<hash>/`.  The global brainstem's
built-in `Twin` agent (https://github.com/kody-w/rapp-installer) reaches
every workspace under that folder — boot, chat, list — so any twin
hatched by this tool becomes addressable through the parent immediately.

Two ways to invoke
------------------

1) **Drop-in portable agent.**  Copy this file into the global brainstem's
   agents folder.  It exposes a `HatchTwinEgg` tool with actions
   `hatch / rollback / status / list_twins`.

       cp twin_egg_hatcher_agent.py ~/.brainstem/src/rapp_brainstem/agents/

2) **Standalone CLI.**  Just run it.

       # auto-detect from a cloned twin repo
       gh repo clone kody-w/heimdall && cd heimdall
       python twin_egg_hatcher_agent.py hatch

       # explicit source (public twin)
       python twin_egg_hatcher_agent.py hatch --source kody-w/heimdall

       # private twin via local .egg
       python twin_egg_hatcher_agent.py hatch --egg ~/Downloads/botsinblazers.egg

       python twin_egg_hatcher_agent.py status
       python twin_egg_hatcher_agent.py list-twins
       python twin_egg_hatcher_agent.py rollback --rappid <rappid>

Modes
-----

`mode=twin` (default) keeps the global brainstem pristine — the egg is
unpacked into `~/.rapp/twins/<hash>/` and federates back through the
parent brainstem's built-in `Twin` agent.

`mode=global` is opt-in: unpacks the egg's brainstem-extension files
(organs, senses) onto `$BRAINSTEM_HOME/src/rapp_brainstem/`.  Backed up
+ reversible.

Environment overrides
---------------------

    BRAINSTEM_HOME       defaults to ~/.brainstem
    RAPP_HOME            defaults to ~/.rapp                  (twin estate root)
    TWIN_EGG_HOME        defaults to ~/.twin-egg              (backups, marker)
    GH_TOKEN             optional — needed for private --source repos
"""

from __future__ import annotations


# ═══════════════════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — extracted by kody-w/RAR's build_registry.py via AST.
# ═══════════════════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/twin_egg_hatcher",
    "version": "1.1.1",
    "distinct_from": {"@rapp/egg_hatcher": "egg_hatcher routes any .egg to a handler by its manifest type; this hatcher materializes a twin workspace from a checkout, repo or egg at every scale"},
    "display_name": "HatchTwinEgg",
    "description": (
        "Generic single-file hatcher for any RAPP digital-organism twin. "
        "Loads identity from cwd auto-detect, --source REPO (raw GitHub), "
        "or --egg PATH (zip), then materializes ~/.rapp/twins/<hash>/. The "
        "global brainstem's built-in Twin agent boots/chats with it immediately."
    ),
    "author": "Kody Wildfeuer",
    "tags": ["twin", "egg", "hatcher", "organism", "federation", "single-file", "rapp"],
    "category": "core",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}


import argparse
import io
import json
import os
import re
import shutil
import socket
import sys
import urllib.error
import urllib.request
import uuid
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

HATCHER_VERSION = "1.1.1"  # 1.1.0: multi-scale eggs (neighborhood / swarm / industry / estate)
HATCH_RECEIPT_NAME = "HATCH_RECEIPT.json"
EGG_SCHEMA = "rapp-egg/2.0"

# Scales the hatcher knows about, from smallest to largest unit of organism.
SCALES = ("agent", "twin", "brainstem", "neighborhood", "swarm", "factory", "industry", "estate")

DEFAULT_BRAINSTEM_HOME = Path(os.environ.get("BRAINSTEM_HOME", str(Path.home() / ".brainstem")))
BRAINSTEM_SRC_SUBPATH = Path("src") / "rapp_brainstem"
TWIN_EGG_HOME = Path(os.environ.get("TWIN_EGG_HOME", str(Path.home() / ".twin-egg")))
BACKUPS_DIR = TWIN_EGG_HOME / "backups"          # mode=global only
RAPP_HOME = Path(os.environ.get("RAPP_HOME", str(Path.home() / ".rapp")))
TWINS_DIR = RAPP_HOME / "twins"
TRASH_DIR = TWINS_DIR / ".trash"
# Per-scale workspace roots (created lazily).
NEIGHBORHOODS_DIR = RAPP_HOME / "neighborhoods"
SWARMS_DIR        = RAPP_HOME / "swarms"
FACTORIES_DIR     = RAPP_HOME / "factories"
INDUSTRIES_DIR    = RAPP_HOME / "industries"
ESTATES_DIR       = RAPP_HOME / "estates"
LEVIATHANS_DIR    = RAPP_HOME / "leviathans"
SCALE_ROOTS = {
    "twin":         TWINS_DIR,
    "brainstem":    TWINS_DIR,  # same root — a brainstem-shaped egg is a single twin
    "neighborhood": NEIGHBORHOODS_DIR,
    "swarm":        SWARMS_DIR,
    "factory":      FACTORIES_DIR,
    "industry":     INDUSTRIES_DIR,
    "estate":       ESTATES_DIR,
}

GITHUB_RAW = "https://raw.githubusercontent.com"
GITHUB_API = "https://api.github.com"

# Files we copy from a twin source by default.  agents/ contents are
# enumerated separately.
KNOWN_TOP_FILES = (
    "rappid.json", "soul.md", "manifest.json",
    "members.json", "neighbors.json",
)

# Inside an .egg zip, twin files live under `repo/` (per the
# brainstem-egg/2.1 convention from twin_agent.py).
EGG_REPO_PREFIX = "repo/"

SNAPSHOT_IGNORES = shutil.ignore_patterns(
    "__pycache__", "*.pyc", ".venv", "venv", ".pytest_cache",
    ".brainstem_data", ".brainstem_book.json", "*.log",
)


# ---------------------------------------------------------------------------
# BasicAgent shim — works inside the brainstem and standalone.
# ---------------------------------------------------------------------------

try:
    from agents.basic_agent import BasicAgent  # type: ignore
except Exception:  # pragma: no cover - standalone fallback
    class BasicAgent:  # type: ignore[no-redef]
        def __init__(self, name: Optional[str] = None, metadata: Optional[Dict[str, Any]] = None):
            self.name = name or getattr(self, "name", "BasicAgent")
            self.metadata = metadata or getattr(self, "metadata", {})

        def perform(self, **kwargs: Any) -> str:
            return "Not implemented."


# ---------------------------------------------------------------------------
# Path / id helpers
# ---------------------------------------------------------------------------

def _ts() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")


def _name_from_namespace(ns: str) -> Optional[str]:
    """`@owner/slug` → `slug` (the readable end), if it looks like a v2 namespace."""
    if not ns:
        return None
    s = ns.lstrip("@")
    if "/" in s:
        return s.split("/", 1)[1] or None
    return s or None


def _name_from_rappid(rappid: str) -> Optional[str]:
    """Extract the slug from a rappid. Accepts the consolidated form
    `rappid:@owner/slug:HEX64` and the legacy `rappid:v2:KIND:@owner/slug:HASH@...`."""
    # Consolidated: no v<n>:kind: segment, slug runs up to the final ':<hex>'.
    m = re.match(r"^rappid:@[^/]+/([^:]+):[a-f0-9]+$", rappid)
    if m:
        return m.group(1)
    m = re.match(r"^rappid:v\d+:[^:]+:@[^/]+/([^:]+):", rappid)
    return m.group(1) if m else None


def _resolve_name(rj: Dict[str, Any]) -> str:
    """Best-effort display name from any rappid.json shape."""
    return (
        rj.get("name")
        or rj.get("display_name")
        or rj.get("repo")
        or _name_from_namespace(rj.get("namespace", ""))
        or _name_from_rappid(rj.get("rappid", ""))
        or "twin"
    )


def _hash_from_rappid(rappid: str) -> str:
    """Workspace dirname for a rappid.  Handles:
      - consolidated rappids (`rappid:@owner/slug:HEX64`, 256-bit)
      - v2 rappids (`rappid:v2:...:HEX32@...`)
      - bare-UUID rappids (legacy v1.x front doors like Heimdall)."""
    if rappid.startswith("rappid:"):
        m = re.search(r":([a-f0-9]{64})$|:([a-f0-9]{32})@", rappid)
        if m:
            return m.group(1) or m.group(2)
    return rappid


def _inside(folder: Path, name: str) -> Path:
    """folder/name, refused if that is not in the folder: an egg can come from a stranger."""
    path = folder / name
    if ".." in Path(name).parts or folder not in path.parents:
        raise ValueError(f"this points outside the twin's own folder: {name}")
    return path


def _workspace_for(rappid: str) -> Path:
    return _inside(TWINS_DIR, _hash_from_rappid(rappid))


def brainstem_src() -> Path:
    return DEFAULT_BRAINSTEM_HOME / BRAINSTEM_SRC_SUBPATH


# ---------------------------------------------------------------------------
# Twin runtime lookup
# ---------------------------------------------------------------------------

PIDS_DIR = RAPP_HOME / "pids"
PORTS_DIR = RAPP_HOME / "ports"


def _safe(rappid: str) -> str:
    return rappid.replace(":", "_").replace("@", "").replace("/", "_")


def _pid_alive(pid: int) -> bool:
    if not pid:
        return False
    try:
        os.kill(pid, 0)
        return True
    except (ProcessLookupError, PermissionError, OSError):
        return False


def _read_int(path: Path) -> Optional[int]:
    try:
        return int(path.read_text().strip())
    except (FileNotFoundError, ValueError):
        return None


def _twin_runtime(rappid: str) -> Dict[str, Any]:
    name = _safe(_hash_from_rappid(rappid))  # as the Twin agent (and Fleet) names them: like the twin's folder
    pid = _read_int(PIDS_DIR / f"{name}.pid") or 0
    port = _read_int(PORTS_DIR / f"{name}.port") or 0
    alive = bool(pid) and _pid_alive(pid)
    return {
        "pid": pid if alive else None,
        "port": port if alive else None,
        "url": f"http://127.0.0.1:{port}" if alive and port else None,
        "running": alive,
    }


# ---------------------------------------------------------------------------
# Source loaders — egg | github | cwd
# ---------------------------------------------------------------------------

class TwinIdentity:
    """The minimum a hatcher needs from any twin source."""

    def __init__(
        self,
        rappid_json: Dict[str, Any],
        soul_md: str,
        agents: Dict[str, str],
        extras: Optional[Dict[str, str]] = None,
        organs: Optional[Dict[str, str]] = None,
        senses: Optional[Dict[str, str]] = None,
        source: str = "",
    ):
        if not rappid_json or not rappid_json.get("rappid"):
            raise ValueError("source did not provide a rappid.json with a 'rappid' field")
        self.rappid_json = rappid_json
        self.rappid: str = rappid_json["rappid"]
        self.name: str = _resolve_name(rappid_json)
        self.kind: str = rappid_json.get("kind") or "personal"
        self.soul_md = soul_md or _placeholder_soul(self.name)
        self.agents = agents or {}
        self.extras = extras or {}
        self.organs = organs or {}
        self.senses = senses or {}
        self.source = source

    def as_dict(self) -> Dict[str, Any]:
        return {
            "rappid": self.rappid,
            "name": self.name,
            "kind": self.kind,
            "source": self.source,
            "agents_count": len(self.agents),
            "extras_count": len(self.extras),
            "organs_count": len(self.organs),
            "senses_count": len(self.senses),
        }


def _placeholder_soul(name: str) -> str:
    return f"# soul.md — {name}\n\n(Source provided no soul.md.  Replace this with the twin's persona.)\n"


def load_from_cwd(cwd: Optional[Path] = None) -> TwinIdentity:
    cwd = cwd or Path.cwd()
    rj_path = cwd / "rappid.json"
    if not rj_path.exists():
        raise FileNotFoundError(f"No rappid.json in {cwd}; pass --source REPO or --egg PATH.")
    rj = json.loads(rj_path.read_text(encoding="utf-8"))
    soul = (cwd / "soul.md").read_text(encoding="utf-8") if (cwd / "soul.md").exists() else ""
    agents = _read_dir_files(cwd / "agents", suffix=".py")
    organs = _read_dir_files(cwd / "organs", suffix=".py")
    senses = _read_dir_files(cwd / "senses", suffix=".py")
    extras = {}
    for name in KNOWN_TOP_FILES:
        if name in ("rappid.json", "soul.md"):
            continue
        p = cwd / name
        if p.exists():
            extras[name] = p.read_text(encoding="utf-8")
    return TwinIdentity(rj, soul, agents, extras, organs, senses, source=f"cwd:{cwd}")


def _read_dir_files(d: Path, suffix: str) -> Dict[str, str]:
    if not d.is_dir():
        return {}
    out: Dict[str, str] = {}
    for p in sorted(d.iterdir()):
        if p.is_file() and p.suffix == suffix and not p.name.startswith("_"):
            out[p.name] = p.read_text(encoding="utf-8")
    return out


def load_from_egg(egg_path: Path) -> TwinIdentity:
    """Unpack a .egg (zip).  Inside the zip, twin files live under `repo/`
    per brainstem-egg/2.1.  Older eggs that put files at the root also
    work via a fallback."""
    with zipfile.ZipFile(egg_path) as z:
        names = z.namelist()

        def _read(internal: str) -> Optional[str]:
            for prefix in (EGG_REPO_PREFIX, ""):
                full = prefix + internal
                if full in names:
                    return z.read(full).decode("utf-8")
            return None

        def _read_dir(dirname: str, suffix: str) -> Dict[str, str]:
            out: Dict[str, str] = {}
            for prefix in (EGG_REPO_PREFIX, ""):
                base = f"{prefix}{dirname}/"
                for full in names:
                    if not full.startswith(base):
                        continue
                    rel = full[len(base):]
                    if not rel or rel.endswith("/") or "/" in rel:
                        continue
                    if not rel.endswith(suffix) or rel.startswith("_"):
                        continue
                    out[rel] = z.read(full).decode("utf-8")
                if out:
                    break
            return out

        rj_text = _read("rappid.json")
        if not rj_text:
            raise ValueError(f"Egg {egg_path} has no rappid.json")
        rj = json.loads(rj_text)
        soul = _read("soul.md") or ""
        agents = _read_dir("agents", ".py")
        organs = _read_dir("organs", ".py")
        senses = _read_dir("senses", ".py")
        extras = {}
        for name in KNOWN_TOP_FILES:
            if name in ("rappid.json", "soul.md"):
                continue
            content = _read(name)
            if content is not None:
                extras[name] = content
    return TwinIdentity(rj, soul, agents, extras, organs, senses, source=f"egg:{egg_path}")


def _parse_source(source: str) -> Tuple[str, str, str]:
    """Accept `owner/repo`, `owner/repo@branch`, `github.com/owner/repo`,
    or `https://github.com/owner/repo[/tree/branch]`.  Returns (owner, repo, branch)."""
    s = source.strip()
    branch = "main"
    s = re.sub(r"^https?://", "", s)
    s = s.removeprefix("github.com/")
    s = s.removeprefix("raw.githubusercontent.com/")
    if "@" in s and "/" in s.split("@")[0]:
        s, branch = s.rsplit("@", 1)
    m = re.match(r"^([^/]+)/([^/]+)(/tree/([^/]+))?(/.*)?$", s)
    if not m:
        raise ValueError(f"Could not parse source: {source!r}")
    owner = m.group(1)
    repo = m.group(2)
    if m.group(4):
        branch = m.group(4)
    return owner, repo, branch


def _gh_fetch(url: str) -> Optional[bytes]:
    headers = {"User-Agent": "twin-egg-hatcher/1.0"}
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"token {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            if r.status == 200:
                return r.read()
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError):
        return None
    return None


def load_from_github(source: str) -> TwinIdentity:
    owner, repo, branch = _parse_source(source)
    raw_base = f"{GITHUB_RAW}/{owner}/{repo}/{branch}"

    def _raw(rel: str) -> Optional[str]:
        data = _gh_fetch(f"{raw_base}/{rel}")
        return data.decode("utf-8") if data else None

    def _list_dir(rel: str, suffix: str) -> Dict[str, str]:
        api = f"{GITHUB_API}/repos/{owner}/{repo}/contents/{rel}?ref={branch}"
        data = _gh_fetch(api)
        if not data:
            return {}
        try:
            entries = json.loads(data.decode("utf-8"))
        except json.JSONDecodeError:
            return {}
        if not isinstance(entries, list):
            return {}
        out: Dict[str, str] = {}
        for e in entries:
            if e.get("type") != "file":
                continue
            name = e.get("name", "")
            if not name.endswith(suffix) or name.startswith("_"):
                continue
            content = _raw(f"{rel}/{name}")
            if content is not None:
                out[name] = content
        return out

    rj_text = _raw("rappid.json")
    if not rj_text:
        raise ValueError(f"github.com/{owner}/{repo}@{branch} has no rappid.json (or it's private — try GH_TOKEN).")
    rj = json.loads(rj_text)
    soul = _raw("soul.md") or ""
    agents = _list_dir("agents", ".py")
    organs = _list_dir("organs", ".py")
    senses = _list_dir("senses", ".py")
    extras = {}
    for name in KNOWN_TOP_FILES:
        if name in ("rappid.json", "soul.md"):
            continue
        content = _raw(name)
        if content is not None:
            extras[name] = content
    return TwinIdentity(rj, soul, agents, extras, organs, senses, source=f"github:{owner}/{repo}@{branch}")


def load_identity(*, egg: Optional[str], source: Optional[str], cwd: Optional[Path] = None) -> TwinIdentity:
    if egg:
        return load_from_egg(Path(egg).expanduser().resolve())
    if source:
        return load_from_github(source)
    return load_from_cwd(cwd)


# ---------------------------------------------------------------------------
# Multi-scale egg dispatch — hatch any unit of the organism (rapp-egg/2.0).
# ---------------------------------------------------------------------------
#
# A rapp-egg/2.0 manifest declares its `scale` (agent / twin / brainstem /
# neighborhood / swarm / factory / industry / estate).  The dispatcher reads
# the manifest, then routes to the right unpacker.  Older single-twin eggs
# (no manifest, files under `repo/`) keep working via the legacy path.
# ---------------------------------------------------------------------------


def _read_egg_manifest(egg_path: Path) -> Optional[Dict[str, Any]]:
    """Return the manifest.json dict if the egg has one, else None (legacy)."""
    with zipfile.ZipFile(egg_path) as z:
        names = set(z.namelist())
        for cand in ("manifest.json", "egg.json", "repo/manifest.json"):
            if cand in names:
                try:
                    return json.loads(z.read(cand).decode("utf-8"))
                except json.JSONDecodeError:
                    return None
    return None


def hatch_egg(egg: str) -> Dict[str, Any]:
    """Entry point for any .egg.  Reads the manifest, dispatches by scale.

    Falls back to the legacy single-twin unpacker (load_from_egg → hatch_twin)
    for older eggs without a manifest.
    """
    egg_path = Path(egg).expanduser().resolve()
    if not egg_path.exists():
        return {"ok": False, "error": f"egg not found: {egg_path}"}

    m = _read_egg_manifest(egg_path)
    scale = (m or {}).get("scale") or "twin"
    if scale not in SCALES:
        return {"ok": False, "error": f"unknown scale '{scale}'.  Known: {SCALES}"}

    if scale in ("twin", "brainstem"):
        return hatch_twin(egg=str(egg_path))
    if scale == "agent":
        return _hatch_agent_egg(egg_path, m or {})
    if scale == "neighborhood":
        return _hatch_neighborhood_egg(egg_path, m or {})
    if scale in ("swarm", "factory", "industry", "estate"):
        return _hatch_container_egg(egg_path, m or {}, scale)
    return {"ok": False, "error": f"scale '{scale}' recognized but not yet implemented"}


def _hatch_agent_egg(egg_path: Path, manifest: Dict[str, Any]) -> Dict[str, Any]:
    """Single-agent egg — drops a `_agent.py` into the brainstem's agents/ folder
    so the next /chat picks it up via load_agents().  The egg should contain
    one or more `*_agent.py` files at the top level (or under `agents/`)."""
    bs_agents = brainstem_src() / "agents"
    if not bs_agents.is_dir():
        return {"ok": False, "scale": "agent", "error": f"brainstem agents dir not found: {bs_agents}"}
    written: List[str] = []
    with zipfile.ZipFile(egg_path) as z:
        for name in z.namelist():
            base = os.path.basename(name)
            if base.endswith("_agent.py"):
                bs_agents.joinpath(base).write_bytes(z.read(name))
                written.append(base)
    return {
        "ok": True,
        "scale": "agent",
        "manifest": manifest,
        "installed_into": str(bs_agents),
        "files_written": written,
        "note": "Next /chat will load the new agent(s) — no restart needed.",
    }


def _hatch_neighborhood_egg(egg_path: Path, manifest: Dict[str, Any]) -> Dict[str, Any]:
    """Neighborhood egg — unpacks `twins/<hash>/...` into ~/.rapp/twins/<hash>/
    for every member.  Also drops a neighborhood roster under
    ~/.rapp/neighborhoods/<neighborhood_hash>/.  The global brainstem's Twin
    agent picks up every workspace immediately."""
    _ensure_dirs()
    NEIGHBORHOODS_DIR.mkdir(parents=True, exist_ok=True)

    members = manifest.get("members") or []
    if not isinstance(members, list):
        return {"ok": False, "scale": "neighborhood", "error": "manifest.members must be a list"}

    n_hash = manifest.get("hash") or _hash_from_rappid(manifest.get("rappid", "")) or "neighborhood"
    n_dir = _inside(NEIGHBORHOODS_DIR, n_hash)
    n_dir.mkdir(parents=True, exist_ok=True)

    extracted_per_twin: Dict[str, int] = {}
    members_summary: List[Dict[str, Any]] = []

    with zipfile.ZipFile(egg_path) as z:
        all_names = z.namelist()
        for member in members:
            mhash = member.get("hash")
            if not mhash:
                continue
            ws = _inside(TWINS_DIR, mhash)
            ws.mkdir(parents=True, exist_ok=True)
            (ws / "agents").mkdir(exist_ok=True)
            (ws / ".brainstem_data").mkdir(exist_ok=True)
            prefix = f"twins/{mhash}/"
            count = 0
            for n in all_names:
                if not n.startswith(prefix):
                    continue
                rel = n[len(prefix):]
                if not rel or rel.endswith("/"):
                    continue
                if rel.endswith("/.keep"):
                    # Re-create empty dir, skip placeholder file
                    _inside(ws, rel[:-len("/.keep")]).mkdir(parents=True, exist_ok=True)
                    continue
                target = _inside(ws, rel)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(z.read(n))
                count += 1
            extracted_per_twin[mhash] = count
            members_summary.append({
                "name": member.get("name"),
                "hash": mhash,
                "rappid": member.get("rappid"),
                "workspace": str(ws),
                "files_extracted": count,
            })

    # Write the neighborhood roster + hatch receipt.
    (n_dir / "members.json").write_text(
        json.dumps({"members": members_summary}, indent=2),
        encoding="utf-8",
    )
    (n_dir / "rappid.json").write_text(
        json.dumps({
            "schema":  "rapp/1",
            "rappid":  manifest.get("rappid"),
            "hash":    n_hash,
            "kind":    "neighborhood",
            "name":    manifest.get("name"),
            "parent_rappid": manifest.get("parent_rappid"),
            "born_at": manifest.get("born_at"),
            "creator": manifest.get("creator"),
            "description": manifest.get("description"),
        }, indent=2),
        encoding="utf-8",
    )
    (n_dir / HATCH_RECEIPT_NAME).write_text(
        json.dumps({
            "hatcher_version": HATCHER_VERSION,
            "scale": "neighborhood",
            "source": f"egg:{egg_path}",
            "rappid": manifest.get("rappid"),
            "hatched_at": datetime.now(timezone.utc).isoformat(),
            "members": members_summary,
        }, indent=2),
        encoding="utf-8",
    )

    boot = manifest.get("boot_hint", {}).get("ports", {})
    boot_cmds = []
    for m in members_summary:
        port = boot.get(m["name"], "")
        if port:
            boot_cmds.append(
                f"SOUL_PATH={m['workspace']}/soul.md AGENTS_PATH={m['workspace']}/agents "
                f"PORT={port} bash ~/.brainstem/src/rapp_brainstem/start.sh &"
            )

    return {
        "ok": True,
        "scale": "neighborhood",
        "rappid": manifest.get("rappid"),
        "neighborhood_workspace": str(n_dir),
        "members_extracted": members_summary,
        "files_per_twin": extracted_per_twin,
        "boot_commands": boot_cmds,
        "next": [
            "Each member is now under ~/.rapp/twins/<hash>/ — the global brainstem's Twin agent sees them all.",
            "Boot each twin on the suggested port (see boot_commands) to bring the federation alive.",
            "From the global brainstem: Twin(action='list') will enumerate every member.",
        ],
    }


def _hatch_container_egg(egg_path: Path, manifest: Dict[str, Any], scale: str) -> Dict[str, Any]:
    """Best-effort unpacker for swarm/factory/industry/estate eggs.

    The convention: the egg contains nested `children/<scale>/<hash>/...` paths
    where each child is itself a brainstem-scale or neighborhood-scale workspace.
    We extract every child under the appropriate ~/.rapp/<scale>s/<hash>/ root,
    write a roster, and print a recursive next-hatch hint.

    Estates / industries / swarms / factories that don't yet have an
    established workspace shape will land here as a snapshot the user can
    explore.  This is intentionally unopinionated — pick a shape later, add
    a scale-specific handler.
    """
    _ensure_dirs()
    root = SCALE_ROOTS[scale]
    root.mkdir(parents=True, exist_ok=True)
    chash = manifest.get("hash") or _hash_from_rappid(manifest.get("rappid", "")) or scale
    wdir = _inside(root, chash)
    wdir.mkdir(parents=True, exist_ok=True)

    written: List[str] = []
    with zipfile.ZipFile(egg_path) as z:
        for name in z.namelist():
            if name.endswith("/"):
                continue
            target = _inside(wdir, name)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(z.read(name))
            written.append(name)

    (wdir / HATCH_RECEIPT_NAME).write_text(
        json.dumps({
            "hatcher_version": HATCHER_VERSION,
            "scale": scale,
            "source": f"egg:{egg_path}",
            "rappid": manifest.get("rappid"),
            "hatched_at": datetime.now(timezone.utc).isoformat(),
            "files": len(written),
        }, indent=2),
        encoding="utf-8",
    )

    return {
        "ok": True,
        "scale": scale,
        "rappid": manifest.get("rappid"),
        "workspace": str(wdir),
        "files_written": len(written),
        "note": (
            f"Container egg of scale '{scale}' unpacked to {wdir}.  "
            f"Nested children (if any) need to be hatched recursively — point "
            f"the hatcher at each child's egg or workspace."
        ),
    }


# ---------------------------------------------------------------------------
# Hatch / rollback / list / status
# ---------------------------------------------------------------------------

def _ensure_dirs() -> None:
    TWINS_DIR.mkdir(parents=True, exist_ok=True)
    TRASH_DIR.mkdir(parents=True, exist_ok=True)
    PIDS_DIR.mkdir(parents=True, exist_ok=True)
    PORTS_DIR.mkdir(parents=True, exist_ok=True)


def hatch_twin(
    *,
    egg: Optional[str] = None,
    source: Optional[str] = None,
    name: Optional[str] = None,
    description: Optional[str] = None,
) -> Dict[str, Any]:
    _ensure_dirs()
    identity = load_identity(egg=egg, source=source)
    rappid = identity.rappid
    ws = _workspace_for(rappid)

    already = ws.exists() and (ws / "rappid.json").exists()
    ws.mkdir(parents=True, exist_ok=True)
    (ws / "agents").mkdir(exist_ok=True)
    (ws / ".brainstem_data").mkdir(exist_ok=True)

    written: List[str] = []

    # soul.md
    (ws / "soul.md").write_text(identity.soul_md, encoding="utf-8")
    written.append("soul.md")

    # rappid.json — preserve source exactly, plus a hatcher annotation.
    rj = dict(identity.rappid_json)
    if name:
        rj["display_alias"] = name
    if description:
        rj["description"] = description
    rj.setdefault("_hatched_by", "twin_egg_hatcher_agent.py")
    rj.setdefault("_hatcher_version", HATCHER_VERSION)
    (ws / "rappid.json").write_text(json.dumps(rj, indent=2) + "\n", encoding="utf-8")
    written.append("rappid.json")

    # agents + extras
    for fname, content in identity.agents.items():
        (ws / "agents" / fname).write_text(content, encoding="utf-8")
        written.append(f"agents/{fname}")
    for fname, content in identity.extras.items():
        (ws / fname).write_text(content, encoding="utf-8")
        written.append(fname)

    # Hatch receipt
    receipt = {
        "hatcher_version": HATCHER_VERSION,
        "rappid": rappid,
        "name": identity.name,
        "kind": identity.kind,
        "source": identity.source,
        "hatched_at": datetime.now(timezone.utc).isoformat(),
        "workspace": str(ws),
        "files": written,
        "re_hatched": already,
    }
    (ws / HATCH_RECEIPT_NAME).write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")

    return {
        "ok": True,
        "mode": "twin",
        "rappid": rappid,
        "name": identity.name,
        "kind": identity.kind,
        "workspace": str(ws),
        "source": identity.source,
        "re_hatched": already,
        "files_written": written,
        "next": [
            f"From the global brainstem: Twin(action='boot', rappid_uuid='{rappid}')",
            f"Then chat:                Twin(action='chat', rappid_uuid='{rappid}', message='hello')",
            "Un-hatch this twin:       python twin_egg_hatcher_agent.py rollback --rappid '<rappid>'",
        ],
    }


def rollback_twin(*, rappid: Optional[str] = None) -> Dict[str, Any]:
    if not rappid:
        # Best-effort: roll back the cwd-detected twin.
        try:
            identity = load_from_cwd()
            rappid = identity.rappid
        except Exception as e:
            return {"ok": False, "error": f"No --rappid given and cwd auto-detect failed: {e}"}
    ws = _workspace_for(rappid)
    if not ws.exists():
        return {"ok": False, "error": f"No twin workspace at {ws}."}
    TRASH_DIR.mkdir(parents=True, exist_ok=True)
    dest = TRASH_DIR / f"{ws.name}-{_ts()}"
    shutil.move(str(ws), str(dest))
    return {
        "ok": True,
        "rappid": rappid,
        "trashed_to": str(dest),
        "note": "Workspace moved to ~/.rapp/twins/.trash/ — restore with `mv` if you change your mind.",
    }


def list_twins() -> Dict[str, Any]:
    _ensure_dirs()
    twins: List[Dict[str, Any]] = []
    for entry in sorted(p for p in TWINS_DIR.iterdir() if p.is_dir() and p.name != ".trash"):
        rj_path = entry / "rappid.json"
        if not rj_path.exists():
            continue
        try:
            rj = json.loads(rj_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        rappid = rj.get("rappid") or ""
        rt = _twin_runtime(rappid)
        receipt_path = entry / HATCH_RECEIPT_NAME
        receipt: Optional[Dict[str, Any]] = None
        if receipt_path.exists():
            try:
                receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                receipt = None
        twins.append({
            "name": _resolve_name(rj),
            "kind": rj.get("kind"),
            "rappid": rappid,
            "hash": entry.name,
            "workspace": str(entry),
            "running": rt["running"],
            "url": rt["url"],
            "pid": rt["pid"],
            "hatched_by": (receipt or {}).get("hatcher_version") or rj.get("_hatcher_version"),
            "source": (receipt or {}).get("source"),
        })
    return {
        "twins_dir": str(TWINS_DIR),
        "count": len(twins),
        "twins": twins,
    }


def _global_brainstem_reachable() -> Dict[str, Any]:
    info: Dict[str, Any] = {"port": 7071}
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.3)
    try:
        sock.connect(("127.0.0.1", 7071))
        info["listening"] = True
    except (OSError, socket.timeout):
        info["listening"] = False
    finally:
        sock.close()
    return info


def status() -> Dict[str, Any]:
    twin_list = list_twins()
    return {
        "hatcher_version": HATCHER_VERSION,
        "global_brainstem": {
            "home": str(DEFAULT_BRAINSTEM_HOME),
            "src": str(brainstem_src()),
            "src_exists": brainstem_src().exists(),
            "runtime": _global_brainstem_reachable(),
        },
        "twins_dir": twin_list["twins_dir"],
        "twins_total": twin_list["count"],
        "twins": [
            {"name": t["name"], "rappid": t["rappid"], "hash": t["hash"][:8] + "…", "running": t["running"]}
            for t in twin_list["twins"]
        ],
    }


# ---------------------------------------------------------------------------
# Global-mode hatch (opt-in, mutates brainstem source)
# ---------------------------------------------------------------------------

def _ensure_global_home() -> None:
    TWIN_EGG_HOME.mkdir(parents=True, exist_ok=True)
    BACKUPS_DIR.mkdir(parents=True, exist_ok=True)


def hatch_global(*, egg: Optional[str] = None, source: Optional[str] = None) -> Dict[str, Any]:
    src = brainstem_src()
    if not src.exists():
        return {"ok": False, "mode": "global", "error": f"Brainstem source not found at {src}."}
    identity = load_identity(egg=egg, source=source)
    if not identity.organs and not identity.senses:
        return {
            "ok": False, "mode": "global",
            "error": "Source has no organs/ or senses/ — nothing to extend the kernel with.",
        }
    _ensure_global_home()
    backup_path = BACKUPS_DIR / _ts()
    shutil.copytree(src, backup_path, ignore=SNAPSHOT_IGNORES, dirs_exist_ok=False)
    written: List[str] = []
    for fname, content in identity.organs.items():
        target = src / "utils" / "organs" / fname
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        written.append(f"utils/organs/{fname}")
    for fname, content in identity.senses.items():
        target = src / "utils" / "senses" / fname
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        written.append(f"utils/senses/{fname}")
    (src / HATCH_RECEIPT_NAME).write_text(
        json.dumps({
            "hatcher_version": HATCHER_VERSION,
            "mode": "global",
            "rappid": identity.rappid,
            "source": identity.source,
            "backup": str(backup_path),
            "files": written,
            "hatched_at": datetime.now(timezone.utc).isoformat(),
        }, indent=2) + "\n",
        encoding="utf-8",
    )
    return {
        "ok": True,
        "mode": "global",
        "rappid": identity.rappid,
        "brainstem_src": str(src),
        "backup": str(backup_path),
        "files_written": written,
    }


def rollback_global() -> Dict[str, Any]:
    if not BACKUPS_DIR.exists():
        return {"ok": False, "mode": "global", "error": "No backups dir."}
    backups = sorted(p for p in BACKUPS_DIR.iterdir() if p.is_dir())
    if not backups:
        return {"ok": False, "mode": "global", "error": "No backups."}
    snap = backups[-1]
    src = brainstem_src()
    if not src.exists():
        return {"ok": False, "mode": "global", "error": f"Brainstem source missing at {src}."}
    # Pre-rollback safety snapshot
    _ensure_global_home()
    safety = BACKUPS_DIR / f"{_ts()}-pre-rollback"
    shutil.copytree(src, safety, ignore=SNAPSHOT_IGNORES, dirs_exist_ok=False)
    for child in src.iterdir():
        if child.is_dir():
            shutil.rmtree(child)
        else:
            child.unlink()
    for child in snap.iterdir():
        tgt = src / child.name
        if child.is_dir():
            shutil.copytree(child, tgt)
        else:
            shutil.copy2(child, tgt)
    return {
        "ok": True, "mode": "global",
        "restored_from": str(snap),
        "pre_rollback_safety_backup": str(safety),
    }


# ---------------------------------------------------------------------------
# Portable agent
# ---------------------------------------------------------------------------

class HatchTwinEggAgent(BasicAgent):
    """Generic twin egg hatcher.

    Loads a twin's identity from a local .egg, a public/private GitHub repo,
    or the current working directory.  Materializes a `~/.rapp/twins/<hash>/`
    workspace so the global brainstem's built-in `Twin` agent can boot and
    chat with it.
    """

    def __init__(self) -> None:
        self.name = "HatchTwinEgg"
        self.metadata = {
            "name": self.name,
            "description": (
                "Hatch a twin from any source — a local .egg file, a public/private "
                "GitHub twin repo (e.g. 'kody-w/heimdall'), or the current directory "
                "if it contains a rappid.json.  Materializes ~/.rapp/twins/<hash>/ "
                "so the global brainstem's Twin agent can boot and chat with it."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["hatch", "rollback", "status", "list_twins"],
                        "description": "What to do.  Defaults to 'status'.",
                    },
                    "mode": {
                        "type": "string",
                        "enum": ["twin", "global"],
                        "description": "Where to hatch.  'twin' (default) = local workspace; 'global' = extend kernel.",
                    },
                    "source": {
                        "type": "string",
                        "description": "owner/repo or github URL (e.g. 'kody-w/heimdall').  Set GH_TOKEN for private repos.",
                    },
                    "egg": {
                        "type": "string",
                        "description": "Path to a .egg file (zip).  Used for private/air-gapped twins.",
                    },
                    "name": {
                        "type": "string",
                        "description": "Optional alias to record alongside the source's rappid.json (does not change rappid).",
                    },
                    "description": {
                        "type": "string",
                        "description": "Optional human description recorded in the twin's rappid.json.",
                    },
                    "rappid": {
                        "type": "string",
                        "description": "For action='rollback', the rappid of the twin to un-hatch (default: cwd auto-detect).",
                    },
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs: Any) -> str:
        action = str(kwargs.get("action") or "status").lower().replace("-", "_")
        mode = str(kwargs.get("mode") or "twin").lower()
        try:
            if action == "hatch":
                if mode == "global":
                    result = hatch_global(egg=kwargs.get("egg"), source=kwargs.get("source"))
                elif kwargs.get("egg"):
                    # Egg path always routes through the scale-aware dispatcher —
                    # it'll DTRT for agent / twin / brainstem / neighborhood / etc.
                    result = hatch_egg(kwargs["egg"])
                else:
                    result = hatch_twin(
                        egg=kwargs.get("egg"),
                        source=kwargs.get("source"),
                        name=kwargs.get("name"),
                        description=kwargs.get("description"),
                    )
            elif action == "rollback":
                if mode == "global":
                    result = rollback_global()
                else:
                    result = rollback_twin(rappid=kwargs.get("rappid"))
            elif action == "list_twins":
                result = list_twins()
            elif action == "status":
                result = status()
            else:
                result = {"ok": False, "error": f"Unknown action: {action}"}
        except Exception as exc:
            result = {"ok": False, "error": str(exc), "action": action, "mode": mode}
        return json.dumps(result, indent=2)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def _print(obj: Any) -> None:
    if isinstance(obj, (dict, list)):
        print(json.dumps(obj, indent=2))
    else:
        print(obj)


def _cli(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(
        prog="twin_egg_hatcher_agent.py",
        description="Generic single-file hatcher — any twin from any source.",
    )
    sub = parser.add_subparsers(dest="cmd")

    p_hatch = sub.add_parser("hatch", help="Hatch a twin (default mode=twin).")
    p_hatch.add_argument("--mode", choices=["twin", "global"], default="twin")
    p_hatch.add_argument("--source", help="owner/repo or github URL (e.g. kody-w/heimdall).")
    p_hatch.add_argument("--egg", help="Path to a .egg file (zip).")
    p_hatch.add_argument("--name", help="Optional display alias.")
    p_hatch.add_argument("--description", help="Optional description.")

    p_roll = sub.add_parser("rollback", help="Un-hatch.")
    p_roll.add_argument("--mode", choices=["twin", "global"], default="twin")
    p_roll.add_argument("--rappid", help="Rappid of the twin to remove.")

    sub.add_parser("status", help="Show hatcher + brainstem + twins state.")
    sub.add_parser("list-twins", aliases=["list_twins", "list", "twins"], help="List all hatched twins.")

    if not argv:
        argv = ["status"]
    ns = parser.parse_args(argv)
    cmd = ns.cmd or "status"

    if cmd == "hatch":
        if ns.mode == "global":
            _print(hatch_global(egg=ns.egg, source=ns.source))
        elif ns.egg:
            # Scale-aware: dispatch based on the egg's manifest.json.
            _print(hatch_egg(ns.egg))
        else:
            _print(hatch_twin(egg=ns.egg, source=ns.source, name=ns.name, description=ns.description))
    elif cmd == "rollback":
        if ns.mode == "global":
            _print(rollback_global())
        else:
            _print(rollback_twin(rappid=ns.rappid))
    elif cmd == "status":
        _print(status())
    elif cmd in ("list-twins", "list_twins", "list", "twins"):
        _print(list_twins())
    else:
        parser.print_help()
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(_cli(sys.argv[1:]))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
