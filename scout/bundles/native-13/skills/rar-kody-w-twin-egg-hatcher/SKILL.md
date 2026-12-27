---
name: "rar-kody-w-twin-egg-hatcher"
description: "Hatch a twin from any source \u2014 a local .egg file, a public/private GitHub twin repo (e.g. 'kody-w/heimdall'), or the current directory if it contains a rappid.json.  Materializes ~/.rapp/twins/<hash>/ so the global brainstem's Twin agent can boot and chat with it."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/twin_egg_hatcher", "rar_sha256": "b387ad727b7f5fc3d0f753bcdb3fb52d176b89f29809165a83d19a67b8399fc3", "source_kind": "rar-agent", "source_commit": "83093c4c798a24eba936bf58cb93850cae7e71e5", "version": "1.1.1", "author": "Kody Wildfeuer", "tags": ["twin", "egg", "hatcher", "organism", "federation", "single-file", "rapp"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@kody-w/twin_egg_hatcher`. The original RAPP
agent is preserved byte-for-byte in `twin_egg_hatcher_agent.py` and in the RCI capsule.

When Scout can execute local files, resolve this skill directory and run:

```bash
python3 scripts/run_agent.py --preflight
echo '{}' | python3 scripts/run_agent.py
```

Pass the real JSON arguments instead of `{}`. The runner verifies the linked
agent SHA-256 before importing it. If preflight reports a host dependency that
Scout cannot satisfy, use the `brainstem_chat` MCP tool to run the canonical
agent in the user's Brainstem. Never paraphrase the factory or agent into a new
implementation. The generic direct-file commands in the generated Toaster
section are recovery guidance; Scout should prefer the verified runner.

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
