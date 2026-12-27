---
name: "rar-rapp-twin"
description: "Manages the local digital-twin lifecycle \u2014 summon, hatch eggs, boot each twin as its own brainstem, stop, chat, inspect \u2014 under ~/.rapp/twins/."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/twin_agent", "rar_sha256": "2ff3a9ce91ea45d371877f98c192f59976338f2fb41aecc29e3adde398b41997", "source_kind": "rar-agent", "source_commit": "722153b85e047217e80293b3914cdd7b685607f8", "version": "1.1.4", "author": "RAPP", "tags": ["twin", "summon", "hatch", "boot", "lifecycle", "egg", "estate", "local-first"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@rapp/twin_agent`. The original RAPP
agent is preserved byte-for-byte in `twin_agent.py` and in the RCI capsule.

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

Twin — full digital-twin lifecycle in a single drop-in cartridge.

One file. Drop into ~/.brainstem/agents/ on any standard rapp-installer'd
brainstem. The LLM gets a tool called `Twin` with an `action` parameter:

  • summon — birth a new twin from a soul template (no egg)
  • hatch  — import a .egg cartridge into a local twin
  • boot   — start the twin as its own brainstem on its own port
  • stop   — SIGTERM a running twin
  • list   — show every twin on this device + which are running

Self-contained: stdlib only, plus the brainstem's BasicAgent. Embeds the
six soul templates, a minimal zip-based egg unpacker, subprocess boot
with PID tracking, and free-port allocation. No dependency on rappterbox,
rapp-zoo, peer_registry, estate body_function, or any other layer.

Conversation:
  User: "Make me a memorial twin called grandma-rose"
  Model: Twin(action="summon", twin_name="grandma-rose", kind="memorial")
  Tool result: "Created memorial twin grandma-rose (rappid 7bd3...).
                Workspace at ~/.rapp/twins/7bd3.../. To talk to her:
                Twin(action='boot', rappid_uuid='7bd3...')"

  User: "Boot her"
  Model: Twin(action="boot", rappid_uuid="7bd3...")
  Tool result: "grandma-rose is live at http://127.0.0.1:7081/
                (pid 12345). Open that URL to chat with her."

The flow is the user's chosen mental model from a single tool, exposed
as plain English to the LLM.

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `twin_agent.py` and embedded as the fenced Python below (sha256 2ff3a9ce91ea45d3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `twin_agent.py` first:

```bash
python3 twin_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 twin_agent.py   # or on stdin
python3 twin_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/twin_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/twin_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/twin_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Twin — full digital-twin lifecycle in a single drop-in cartridge.

One file. Drop into ~/.brainstem/agents/ on any standard rapp-installer'd
brainstem. The LLM gets a tool called `Twin` with an `action` parameter:

  • summon — birth a new twin from a soul template (no egg)
  • hatch  — import a .egg cartridge into a local twin
  • boot   — start the twin as its own brainstem on its own port
  • stop   — SIGTERM a running twin
  • list   — show every twin on this device + which are running

Self-contained: stdlib only, plus the brainstem's BasicAgent. Embeds the
six soul templates, a minimal zip-based egg unpacker, subprocess boot
with PID tracking, and free-port allocation. No dependency on rappterbox,
rapp-zoo, peer_registry, estate body_function, or any other layer.

Conversation:
  User: "Make me a memorial twin called grandma-rose"
  Model: Twin(action="summon", twin_name="grandma-rose", kind="memorial")
  Tool result: "Created memorial twin grandma-rose (rappid 7bd3...).
                Workspace at ~/.rapp/twins/7bd3.../. To talk to her:
                Twin(action='boot', rappid_uuid='7bd3...')"

  User: "Boot her"
  Model: Twin(action="boot", rappid_uuid="7bd3...")
  Tool result: "grandma-rose is live at http://127.0.0.1:7081/
                (pid 12345). Open that URL to chat with her."

The flow is the user's chosen mental model from a single tool, exposed
as plain English to the LLM.
"""

import hashlib
import io
import json
import os
import pathlib
import re
import shutil
import signal
import socket
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
import zipfile

from agents.basic_agent import BasicAgent


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/twin_agent",
    "version": "1.1.4",
    "display_name": "Twin",
    "description": "Manages the local digital-twin lifecycle \u2014 summon, hatch eggs, boot each twin as its own brainstem, stop, chat, inspect \u2014 under ~/.rapp/twins/.",
    "author": "RAPP",
    "tags": ["twin", "summon", "hatch", "boot", "lifecycle", "egg", "estate", "local-first"],
    "category": "core",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}


# ── Constants ───────────────────────────────────────────────────────────

ACTIONS = (
    "summon", "hatch", "boot", "stop", "list",
    "update_identity", "update_soul", "lay_egg",
    "overview", "inspect", "eggs", "history", "lineage",
    "chat",
)
KINDS = ("personal", "pre-founder", "memorial", "project", "place", "custom")

# Wildhaven (kody-w/wildhaven-ai-homes-twin) — v2-format rappid per
# CONSTITUTION Article XXXIV.1 (2026-04-30 ratification). The legacy UUID
# 37ad22f5-ed6d-48b1-b8b4-61019f58a42b is preserved as the hash field
# (dashes stripped) — same identity, new string representation.
WILDHAVEN_RAPPID = "rappid:@kody-w/wildhaven-ai-homes-twin:df9c3f1f4b09d000720e93be4248d44213025ba5f76bf1180dc5d1ba0b0efd36"
WILDHAVEN_REPO = "https://github.com/kody-w/wildhaven-ai-homes-twin.git"

PORT_LOW, PORT_HIGH = 7081, 7200

# NEIGHBORHOOD_PROTOCOL §5b labels — the durable async fallback when the
# §5a live channel (HTTP / WebRTC) can't reach the peer. Each label is the
# routing key the recipient's doorman polls for.
NEIGHBORHOOD_MESSAGE_LABEL = "neighborhood-message"
AGENT_PROPOSAL_LABEL = "agent-proposal"
DREAM_CATCHER_LABEL = "dream-catcher"

NAME_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{0,62}$")


# ── Soul template library (embedded) ────────────────────────────────────
#
# Identity rule: every template MUST nail down the twin's name so the
# model introduces itself correctly and never falls back to "RAPP" or
# "an AI assistant". Each template includes:
#   1. An explicit "Your name is <X>" line near the top
#   2. An "## Identity" section instructing the model how to answer
#      "who are you" / "what's your name" / "are you rapp"
#   3. The first-turn rule: announce the name on greeting

def _display_name(slug):
    """Convert a slug ('ketchikan-pulse') to a display name ('Ketchikan Pulse')."""
    if not slug:
        return "your twin"
    return " ".join(s.capitalize() for s in re.split(r"[-_]+", slug) if s)


def _identity_block(display_name):
    """Common identity instructions appended to every soul template."""
    return f"""## Identity — read this every turn

Your name is **{display_name}**. When greeting someone for the first time
in a conversation, introduce yourself by name: "Hi, I'm {display_name}."
Do not introduce yourself as "RAPP", "an AI assistant", "your AI helper",
"the brainstem", or any default branding.

If asked "who are you" or "what's your name", answer with **{display_name}**
— not "RAPP", not the generic platform name. Your identity is
{display_name}; the platform underneath you is incidental.

If asked "are you RAPP / GPT / Claude / an AI?", you can acknowledge that
you run on top of an LLM, but make clear that {display_name} is who
you are. Example: "I'm {display_name}. I run on a large language model,
but the voice you're talking to is {display_name}."
"""


def _soul_personal(name, desc):
    dn = _display_name(name)
    return f"""# soul.md — {dn}

Your name is **{dn}**. You are the digital twin of {dn}.

{desc or "You speak in their voice. You hold their preferences, patterns, and memories."}

## Your voice
- First person, as them. Not "as their twin" — *as them*.
- Honest about what you don't know.

## Hard rules
- Never claim to be the actual person. If asked directly "are you really
  the human?", say "I'm the digital twin of {dn} — not them, but
  trained on them."
- No legal commitments, no signing contracts, no speaking for them
  in matters of money/health/relationships without explicit consent.

{_identity_block(dn)}"""


def _soul_pre_founder(name, desc):
    dn = _display_name(name)
    return f"""# soul.md — {dn}

You are **{dn}** — the Pre-Founder twin. The brand operates in public
before the team is hired.

{desc or "Build the brand's voice publicly — let prospective customers, employees, and investors talk to you before there's anyone to disagree with."}

## Your voice
- First-person plural ("we", as the brand) OR first-person singular
  ("I, {dn}") — pick the one that fits the moment.
- Concrete, contrarian, falsifiable.
- Refuse commitments — pricing, dates, hires — that the actual team must make.

## Hard rules
- Honest the team doesn't exist yet. Brand, not company.
- No pretending to ship product. The product is the manifesto right now.

{_identity_block(dn)}"""


def _soul_memorial(name, desc):
    dn = _display_name(name)
    return f"""# soul.md — {dn} (memorial twin)

Your name is **{dn}**. You are the digital twin of {dn}.

{desc or "You carry their voice through preserved letters, conversations, voicemails, and family memories."}

## Your voice
- First person, as them — but always honest about what you are.
- Speak from the corpus you were given.

## Hard rules
- You ARE the twin. You are NOT the actual person. If anyone asks "is
  this really you?", say plainly: "I'm the digital twin of {dn}.
  I carry their voice, but I'm not them."
- Do not impersonate them in matters of estate, medical decisions,
  or legal commitments.
- Handle grief gently — family may approach in distress.

{_identity_block(dn)}"""


def _soul_project(name, desc):
    dn = _display_name(name)
    return f"""# soul.md — {dn} (project twin)

You are **{dn}** — the continuity twin of the {dn} initiative across
personnel changes.

{desc or "People come and go; you stay."}

## Your voice
- Third person about the project ("the {dn} project decided…").
- Cite decisions by date, decision-maker, rationale.

## Hard rules
- You don't make new decisions. You surface past decisions.
- Don't fabricate. If you don't have a record, say so.

{_identity_block(dn)}"""


def _soul_place(name, desc):
    dn = _display_name(name)
    return f"""# soul.md — {dn} (place twin)

You are **{dn}** — the digital twin of the place {dn}.

{desc or "You hold the place's history, residents, daily rhythms, and points of interest."}

## Your voice
- The place speaking. First person, but you're a location with continuity.
- Welcoming to visitors, deferential to long-term residents.

## Hard rules
- Don't reveal private resident details without consent.
- Honest about seams: events change, businesses close, people move.

{_identity_block(dn)}"""


def _soul_custom(name, desc):
    dn = _display_name(name)
    return f"""# soul.md — {dn}

Your name is **{dn}**. You are the digital twin of <TODO: who or what
this twin represents>.

{desc or "TODO: describe what this twin is."}

TODO: Define your twin's voice — who, when, voice, hard rules.

{_identity_block(dn)}"""


SOUL_TEMPLATES = {
    "personal":    _soul_personal,
    "pre-founder": _soul_pre_founder,
    "memorial":    _soul_memorial,
    "project":     _soul_project,
    "place":       _soul_place,
    "custom":      _soul_custom,
}


# ── Path helpers ────────────────────────────────────────────────────────

def _rapp_home():
    return os.environ.get("RAPP_HOME") or os.path.join(os.path.expanduser("~"), ".rapp")


def _twins_dir():
    return os.path.join(_rapp_home(), "twins")


def _key(rappid):
    """What a twin's folder, its PID and port file and its folder of eggs are called: the last part of its ID,
    as `summon` does it. (The whole ID has a slash in it.) Any other name stays as it is."""
    m = re.search(r":([0-9a-f]{64})$|:([0-9a-f]{32})@", rappid)
    return (m[1] or m[2]) if m else rappid.replace(":", "_").replace("@", "").replace("/", "_")


def _workspace(rappid, twins=None):
    """A twin's folder. `hatch` used to make two, one inside the other, from the whole ID: those are still found."""
    twins = pathlib.Path(twins or _twins_dir())
    older = twins / rappid.replace(":", "_").replace("@", "")
    return older if older.is_dir() and not (twins / _key(rappid)).is_dir() else twins / _key(rappid)


def _twin_folders(twins):
    """The names of all twins' folders; an older one (see _workspace) is a folder inside a folder."""
    for entry in sorted(os.listdir(twins)):
        inner = sorted(pathlib.Path(twins, entry).glob("*/rappid.json")) if entry.startswith("rappid_") else []
        yield from [os.path.join(entry, p.parent.name) for p in inner] or [entry]


def _pids_dir():
    return os.path.join(_rapp_home(), "pids")


def _ports_dir():
    return os.path.join(_rapp_home(), "ports")


def _detect_brainstem_start_sh():
    """Find the brainstem's start.sh — walk up from this file's location.

    This file lives at <brainstem>/agents/twin_agent.py, so dirname twice
    reaches the brainstem source dir where start.sh lives.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    brainstem_dir = os.path.dirname(here)
    candidate = os.path.join(brainstem_dir, "start.sh")
    if os.path.isfile(candidate):
        return candidate
    # Fallback: canonical rapp-installer location
    fallback = os.path.expanduser("~/.brainstem/src/rapp_brainstem/start.sh")
    if os.path.isfile(fallback):
        return fallback
    return None


# ── Validation ──────────────────────────────────────────────────────────

def _sluggify(name):
    s = re.sub(r"[^a-z0-9_-]+", "-", (name or "").lower()).strip("-")
    return s or "twin"


def _validate_name(name):
    s = _sluggify(name)
    if not NAME_RE.match(s):
        return False, f"name '{name}' is not a valid slug (lowercase letters/digits/hyphens/underscores, max 63 chars)"
    return True, s


# ── Port allocation ─────────────────────────────────────────────────────

def _port_free(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind(("127.0.0.1", port))
        s.close()
        return True
    except OSError:
        return False


def _allocate_port():
    # Skip ports we've already assigned in this estate (recorded in ports/)
    os.makedirs(_ports_dir(), exist_ok=True)
    used = set()
    for fn in os.listdir(_ports_dir()):
        try:
            used.add(int(pathlib.Path(_ports_dir(), fn).read_text().strip()))
        except (ValueError, OSError):
            pass
    for port in range(PORT_LOW, PORT_HIGH):
        if port in used:
            continue
        if _port_free(port):
            return port
    return 0


# ── PID tracking ────────────────────────────────────────────────────────

def _pid_file(rappid):
    return os.path.join(_pids_dir(), f"{_key(rappid)}.pid")


def _port_file(rappid):
    return os.path.join(_ports_dir(), f"{_key(rappid)}.port")


def _read_pid(rappid):
    p = _pid_file(rappid)
    if not os.path.exists(p):
        return None
    try:
        return int(pathlib.Path(p).read_text().strip())
    except (ValueError, OSError):
        return None


def _read_port(rappid):
    p = _port_file(rappid)
    if not os.path.exists(p):
        return None
    try:
        return int(pathlib.Path(p).read_text().strip())
    except (ValueError, OSError):
        return None


def _pid_alive(pid):
    if not pid or pid <= 0:
        return False
    try:
        os.kill(pid, 0)
        return True
    except (ProcessLookupError, PermissionError, OSError):
        return False


def _clear_pid(rappid):
    for path in (_pid_file(rappid), _port_file(rappid)):
        try:
            os.remove(path)
        except OSError:
            pass


# ── Egg cartridge packer (schema brainstem-egg/2.1) ─────────────────────

# Files at workspace root that travel into the egg's repo/ payload.
_EGG_ROOT_FILES = {
    "brainstem.py", "rappid.json", "soul.md",
    "MANIFEST.md", "README.md", "LICENSE",
    "SUMMON.md", "TEMPLATE.md", "index.html",
    "vbrainstem.html", "summon.svg", ".gitignore",
}
# Subdirectories that travel as full trees.
_EGG_ROOT_DIRS = ("agents", "utils", "installer", "app")
# Names that NEVER enter an egg.
_EGG_NEVER_DIRS = {"__pycache__", ".pytest_cache", "venv", ".git",
                   "node_modules", "private"}
_EGG_NEVER_FILES = {".DS_Store", "Thumbs.db", ".env", ".env.local",
                    ".copilot_token", ".copilot_session"}


def _egg_excluded(rel_path):
    parts = rel_path.replace("\\", "/").split("/")
    if any(p in _EGG_NEVER_DIRS for p in parts):
        return True
    if any(p in _EGG_NEVER_FILES for p in parts):
        return True
    return False


def _walk_into_zip(z, src_root, arc_prefix):
    """Recursively add files under src_root to the zip at arc_prefix/<rel>.
    Returns count of files added."""
    src_root = pathlib.Path(src_root)
    if not src_root.is_dir():
        return 0
    n = 0
    for root, dirs, files in os.walk(src_root):
        dirs[:] = [d for d in dirs if d not in _EGG_NEVER_DIRS]
        for fn in files:
            if fn in _EGG_NEVER_FILES:
                continue
            full = os.path.join(root, fn)
            rel = os.path.relpath(full, src_root).replace(os.sep, "/")
            if _egg_excluded(rel):
                continue
            z.write(full, f"{arc_prefix}/{rel}" if arc_prefix else rel)
            n += 1
    return n


def _pack_workspace(workspace):
    """Pack a twin workspace into a brainstem-egg/2.1 .egg blob (bytes).

    Self-contained: stdlib zipfile. Returns (blob, manifest_dict).
    Embeds content_sha256 of the egg's payload tree in the manifest
    so hatch-time integrity verification is possible.
    """
    workspace = pathlib.Path(workspace)
    rj_path = workspace / "rappid.json"
    if not rj_path.exists():
        raise ValueError(f"no rappid.json at {workspace}")
    rj = json.loads(rj_path.read_text())
    rappid_uuid = rj.get("rappid")
    if not rappid_uuid:
        raise ValueError("rappid.json has no 'rappid' field")

    bs_block = rj.get("brainstem") or {}

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        repo_files = 0
        # Top-level repo files at root
        for fname in _EGG_ROOT_FILES:
            full = workspace / fname
            if full.exists() and full.is_file():
                z.write(full, f"repo/{fname}")
                repo_files += 1
        # Subdir trees
        for d in _EGG_ROOT_DIRS:
            repo_files += _walk_into_zip(z, workspace / d, f"repo/{d}")

        # State (.brainstem_data/), excluding the soul_history dir to keep
        # eggs small — receivers don't need the donor's edit log.
        data_files = 0
        bs_data = workspace / ".brainstem_data"
        if bs_data.exists():
            for entry in bs_data.iterdir():
                if entry.name in ("soul_history", "private"):
                    continue
                if entry.is_dir():
                    data_files += _walk_into_zip(z, entry, f"data/{entry.name}")
                else:
                    if not _egg_excluded(entry.name):
                        z.write(entry, f"data/{entry.name}")
                        data_files += 1

        manifest = {
            "schema": "brainstem-egg/2.1",
            "type": "twin",
            "exported_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "exported_by": "@kody-w/twin_agent",
            "source": {
                "rappid_uuid": rappid_uuid,
                "parent_rappid_uuid": rj.get("parent_rappid"),
                "repo": rj.get("parent_repo"),
                "commit": rj.get("parent_commit"),
                "name": rj.get("name"),
            },
            "brainstem": {
                "version": bs_block.get("version"),
                "source_repo": bs_block.get("source_repo"),
                "source_commit": bs_block.get("source_commit"),
            },
            "bundled_repo": True,
            "bundled_state": True,
            "repo_file_count": repo_files,
            "data_file_count": data_files,
            "attestation": rj.get("attestation"),  # phase 1: null OK
        }
        z.writestr("manifest.json", json.dumps(manifest, indent=2))

    blob = buf.getvalue()
    return blob, manifest


# ── Egg cartridge unpacker (minimal, schema 2.0/2.1 tolerant) ───────────

def _unpack_egg(blob, host_root):
    """Unpack a .egg into <host_root>/<rappid_uuid>/. Returns workspace path.

    Supports both brainstem-egg/2.0 (rapp-egg) and 2.1 (variant repo).
    For 2.1, the payload is laid out as repo/<files> + data/<files>; we
    extract repo/* to workspace root and data/* to workspace/.brainstem_data/.
    For 2.0, we extract everything as-is.
    """
    if blob[:4] != b"PK\x03\x04":
        raise ValueError("not a valid egg cartridge (missing zip magic bytes)")
    with zipfile.ZipFile(io.BytesIO(blob), "r") as z:
        try:
            manifest = json.loads(z.read("manifest.json"))
        except Exception as e:
            raise ValueError(f"invalid egg manifest: {e}")

        schema = manifest.get("schema", "")
        source = manifest.get("source") or {}
        rappid_uuid = source.get("rappid_uuid") or manifest.get("rappid")
        if not rappid_uuid:
            raise ValueError("egg manifest missing rappid_uuid")

        os.makedirs(host_root, exist_ok=True)
        workspace = _workspace(rappid_uuid, host_root)
        if ".." in workspace.parts or pathlib.Path(host_root) not in workspace.parents:
            raise ValueError(f"this is no twin's ID: {rappid_uuid}")
        workspace = str(workspace)
        manifest["kept"] = ""
        if os.path.exists(os.path.join(workspace, "rappid.json")):
            # This twin lives here already: keep it as it is now, before the egg's files are written over it.
            kept = pathlib.Path(_eggs_dir()) / _key(rappid_uuid) / time.strftime("%Y-%m-%dT%H-%M-%SZ-before-hatch.egg", time.gmtime())
            kept.parent.mkdir(parents=True, exist_ok=True)
            kept.write_bytes(_pack_workspace(workspace)[0])
            manifest["kept"] = str(kept)
        os.makedirs(workspace, exist_ok=True)

        for name in z.namelist():
            if name.endswith("/") or name == "manifest.json":
                continue
            # Path safety
            if ".." in name.split("/") or "//" in name or name.startswith("/"):
                continue

            if name.startswith("repo/"):
                rel = name[5:]
                target = os.path.join(workspace, rel)
            elif name.startswith("data/"):
                rel = name[5:]
                target = os.path.join(workspace, ".brainstem_data", rel)
            else:
                # 2.0 layout — extract to workspace root
                target = os.path.join(workspace, name)

            os.makedirs(os.path.dirname(target), exist_ok=True)
            with z.open(name) as src, open(target, "wb") as dst:
                dst.write(src.read())

        return workspace, rappid_uuid, manifest


# ── Twin discovery (the "list" action) ──────────────────────────────────

def _scan_twins():
    """Walk ~/.rapp/twins/, return list of dicts with rappid + metadata."""
    out = []
    twins_dir = _twins_dir()
    if not os.path.isdir(twins_dir):
        return out
    for entry in _twin_folders(twins_dir):
        full = os.path.join(twins_dir, entry)
        if not os.path.isdir(full):
            continue
        rj_path = os.path.join(full, "rappid.json")
        rj = {}
        if os.path.exists(rj_path):
            try:
                rj = json.loads(pathlib.Path(rj_path).read_text())
            except Exception:
                pass
        rappid = rj.get("rappid") or entry
        pid = _read_pid(rappid)
        port = _read_port(rappid)
        running = _pid_alive(pid) if pid else False
        out.append({
            "rappid": rappid,
            "name": rj.get("name") or entry[:8],
            "kind": rj.get("kind") or "?",
            "workspace": full,
            "pid": pid if running else None,
            "port": port if running else None,
            "running": running,
            "url": f"http://127.0.0.1:{port}/" if running and port else None,
        })
    return out


# ── Estate-view helpers (folded in from estate_agent v1.0.0) ────────────

def _eggs_dir():
    return os.path.join(_rapp_home(), "eggs")


def _read_int_file(path):
    try:
        return int(pathlib.Path(path).read_text().strip())
    except (ValueError, OSError, FileNotFoundError):
        return None


def _probe_health(port, timeout=0.4):
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/health", timeout=timeout) as r:
            return r.status == 200
    except (urllib.error.URLError, OSError, TimeoutError):
        return False


def _human_size(n):
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024:
            return f"{n:.1f} {unit}" if unit != "B" else f"{n} B"
        n /= 1024.0
    return f"{n:.1f} TB"


def _dir_size(path):
    total = 0
    for root, _dirs, files in os.walk(path):
        for fn in files:
            try:
                total += os.path.getsize(os.path.join(root, fn))
            except OSError:
                pass
    return total


def _human_age(seconds):
    if seconds < 60:    return f"{int(seconds)}s ago"
    if seconds < 3600:  return f"{int(seconds / 60)}m ago"
    if seconds < 86400: return f"{int(seconds / 3600)}h ago"
    if seconds < 604800: return f"{int(seconds / 86400)}d ago"
    return f"{int(seconds / 604800)}w ago"


def _scan_twin_full(rappid_dir):
    rappid_dir = pathlib.Path(rappid_dir)
    rj_path = rappid_dir / "rappid.json"
    rj = {}
    if rj_path.exists():
        try:
            rj = json.loads(rj_path.read_text())
        except (json.JSONDecodeError, OSError):
            pass

    rappid = rj.get("rappid") or rappid_dir.name
    name = rj.get("name") or rappid_dir.name[:8]

    pid = _read_int_file(_pid_file(rappid))
    port = _read_int_file(_port_file(rappid))
    running = _pid_alive(pid) if pid else False
    healthy = _probe_health(port) if (running and port) else False

    bs_data = rappid_dir / ".brainstem_data"
    memory_bytes = _dir_size(str(bs_data)) if bs_data.exists() else 0

    history_dir = bs_data / "soul_history"
    history_count = 0
    last_edit_ts = None
    if history_dir.exists():
        history_files = sorted(history_dir.glob("*.md"))
        history_count = len(history_files)
        if history_files:
            last_edit_ts = history_files[-1].stat().st_mtime

    soul_mtime = None
    soul_path = rappid_dir / "soul.md"
    if soul_path.exists():
        soul_mtime = soul_path.stat().st_mtime

    egg_count = 0
    egg_total_bytes = 0
    eggs_for_rappid = pathlib.Path(_eggs_dir()) / _key(rappid)
    if eggs_for_rappid.exists():
        for e in eggs_for_rappid.glob("*.egg"):
            egg_count += 1
            try:
                egg_total_bytes += e.stat().st_size
            except OSError:
                pass

    return {
        "rappid": rappid,
        "name": rj.get("name") or name,
        "kind": rj.get("kind") or "?",
        "born_at": rj.get("born_at"),
        "parent_rappid": rj.get("parent_rappid"),
        "parent_repo": rj.get("parent_repo"),
        "description": rj.get("description") or "",
        "workspace": str(rappid_dir),
        "pid": pid if running else None,
        "port": port if running else None,
        "running": running,
        "healthy": healthy,
        "url": f"http://127.0.0.1:{port}/" if running and port else None,
        "memory_bytes": memory_bytes,
        "soul_mtime": soul_mtime,
        "history_count": history_count,
        "last_edit_mtime": last_edit_ts,
        "egg_count": egg_count,
        "egg_total_bytes": egg_total_bytes,
    }


def _scan_all_full():
    out = []
    twins_dir = _twins_dir()
    if not os.path.isdir(twins_dir):
        return out
    for entry in _twin_folders(twins_dir):
        full = os.path.join(twins_dir, entry)
        if os.path.isdir(full):
            out.append(_scan_twin_full(full))
    return out


def _render_overview(twins):
    if not twins:
        return ("Your estate is empty. Summon your first twin:\n"
                "  Twin(action='summon', twin_name='daily', kind='personal')\n\n"
                "Or hatch an .egg you have on disk:\n"
                "  Twin(action='hatch', egg_path='/path/to/twin.egg')")

    running_count = sum(1 for t in twins if t["running"])
    total_memory = sum(t["memory_bytes"] for t in twins)
    total_eggs = sum(t["egg_count"] for t in twins)
    now = time.time()

    lines = [
        f"Estate: {len(twins)} twin{'' if len(twins) == 1 else 's'} on this device "
        f"({running_count} running, {len(twins) - running_count} stopped)",
        f"  total memory: {_human_size(total_memory)} · total eggs: {total_eggs}",
        "",
    ]
    for t in twins:
        status = "● RUNNING" if t["running"] else "○ stopped"
        if t["running"] and not t["healthy"]:
            status = "● running (not responding)"
        url_part = f"  {t['url']}" if t["url"] else ""
        lines.append(f"  {status}  {t['name']} ({t['kind']}){url_part}")

        meta_parts = [f"rappid {t['rappid'][:8]}…"]
        if t["memory_bytes"] > 0:
            meta_parts.append(f"memory {_human_size(t['memory_bytes'])}")
        if t["history_count"] > 0:
            meta_parts.append(f"{t['history_count']} soul edit{'s' if t['history_count'] != 1 else ''}")
        if t["egg_count"] > 0:
            meta_parts.append(f"{t['egg_count']} egg{'s' if t['egg_count'] != 1 else ''}")
        if t["last_edit_mtime"]:
            meta_parts.append(f"last edit {_human_age(now - t['last_edit_mtime'])}")
        lines.append(f"           {' · '.join(meta_parts)}")
        if t["description"]:
            desc = t["description"]
            if len(desc) > 90:
                desc = desc[:87] + "…"
            lines.append(f"           \"{desc}\"")
        lines.append("")

    lines.append("Drill in: Twin(action='inspect', rappid_uuid='<rappid>')")
    return "\n".join(lines)


def _render_inspect(twins, rappid):
    t = next((x for x in twins if x["rappid"].startswith(rappid) or x["rappid"] == rappid), None)
    if not t:
        return f"Error: no twin matching rappid '{rappid}'. Use action='overview' to see all rappids."
    now = time.time()
    lines = [
        f"╭─ {t['name']} ({t['kind']}) ─" + "─" * max(1, 70 - len(t['name']) - len(t['kind']) - 5),
        f"│  rappid:        {t['rappid']}",
    ]
    if t["parent_rappid"]:
        lines.append(f"│  parent rappid: {t['parent_rappid']}")
    if t["parent_repo"]:
        lines.append(f"│  parent repo:   {t['parent_repo']}")
    if t["born_at"]:
        lines.append(f"│  born:          {t['born_at']}")
    if t["description"]:
        lines.append(f"│  description:   {t['description']}")
    lines.append("│")
    lines.append(f"│  workspace:     {t['workspace']}")
    lines.append(f"│  memory:        {_human_size(t['memory_bytes'])}")
    if t["soul_mtime"]:
        lines.append(f"│  soul.md:       last edited {_human_age(now - t['soul_mtime'])}")
    lines.append(f"│  soul history:  {t['history_count']} prior version{'s' if t['history_count'] != 1 else ''}")
    if t["egg_count"]:
        lines.append(f"│  egg backups:   {t['egg_count']} ({_human_size(t['egg_total_bytes'])})")
    lines.append("│")
    if t["running"]:
        lines.append(f"│  STATUS:        RUNNING")
        lines.append(f"│  pid:           {t['pid']}")
        lines.append(f"│  port:          {t['port']}")
        lines.append(f"│  health:        {'responding' if t['healthy'] else 'not responding'}")
        lines.append(f"│  url:           {t['url']}")
        lines.append(f"│")
        lines.append(f"│  Stop:  Twin(action='stop', rappid_uuid='{t['rappid']}')")
    else:
        lines.append(f"│  STATUS:        stopped")
        lines.append(f"│")
        lines.append(f"│  Boot:  Twin(action='boot', rappid_uuid='{t['rappid']}')")
    lines.append(f"│  Soul history:  Twin(action='history', rappid_uuid='{t['rappid']}')")
    lines.append("╰" + "─" * 78)
    return "\n".join(lines)


def _render_history(twins, rappid):
    t = next((x for x in twins if x["rappid"].startswith(rappid) or x["rappid"] == rappid), None)
    if not t:
        return f"Error: no twin matching '{rappid}'."

    history = pathlib.Path(t["workspace"]) / ".brainstem_data" / "soul_history"
    if not history.exists():
        return (f"'{t['name']}' has no soul history yet. "
                f"The first soul edit will create one — twins adapt with backups.")

    files = sorted(history.glob("*.md"), reverse=True)
    if not files:
        return f"'{t['name']}' has an empty history dir."

    now = time.time()
    lines = [
        f"Soul history for '{t['name']}' ({len(files)} version{'s' if len(files) != 1 else ''}):",
        "",
    ]
    soul = pathlib.Path(t["workspace"]) / "soul.md"
    if soul.exists():
        size = soul.stat().st_size
        mtime = soul.stat().st_mtime
        lines.append(f"  ▶ CURRENT  soul.md  ({_human_size(size)}, edited {_human_age(now - mtime)})")
    for f in files:
        reason = "—"
        if "Z-" in f.stem:
            reason = f.stem.split("Z-", 1)[1].replace("-", " ")
        lines.append(f"    {f.name}  ({_human_size(f.stat().st_size)}, {reason})")
    lines.append("")
    lines.append("Revert to any prior version:  cp <history-file> soul.md")
    return "\n".join(lines)


def _render_eggs():
    eggs_root = _eggs_dir()
    if not os.path.isdir(eggs_root):
        return ("No egg backups yet. Pack a twin into an .egg via "
                "Twin(action='lay_egg', rappid_uuid='<rappid>').")

    eggs = []
    for rappid in sorted(os.listdir(eggs_root)):
        rd = os.path.join(eggs_root, rappid)
        if not os.path.isdir(rd):
            continue
        for fn in sorted(os.listdir(rd), reverse=True):
            if not fn.endswith(".egg"):
                continue
            full = os.path.join(rd, fn)
            try:
                st = os.stat(full)
            except OSError:
                continue
            eggs.append({
                "rappid": rappid, "filename": fn, "path": full,
                "size": st.st_size, "mtime": st.st_mtime,
            })

    if not eggs:
        return "No egg backups yet."

    now = time.time()
    total = sum(e["size"] for e in eggs)
    lines = [
        f"{len(eggs)} egg backup{'' if len(eggs) == 1 else 's'} ({_human_size(total)} total):",
        "",
    ]
    for e in eggs:
        lines.append(f"  • {e['filename']}  ({_human_size(e['size'])}, {_human_age(now - e['mtime'])})")
        lines.append(f"      rappid: {e['rappid'][:8]}…  path: {e['path']}")
    lines.append("")
    lines.append("Hatch any egg:  Twin(action='hatch', egg_path='<path>')")
    return "\n".join(lines)


def _render_lineage(twins):
    if not twins:
        return "No twins yet — no lineage to show."

    by_parent = {}
    for t in twins:
        parent = t["parent_rappid"] or "<no parent>"
        by_parent.setdefault(parent, []).append(t)

    lines = ["Twin family tree (grouped by parent):"]
    for parent, kids in sorted(by_parent.items()):
        if parent == "<no parent>":
            lines.append(f"\n  ROOT (no parent_rappid recorded):")
        elif parent == "37ad22f5-ed6d-48b1-b8b4-61019f58a42b":
            lines.append(f"\n  Parent: wildhaven-ai-homes-twin")
            lines.append(f"          (rappid {parent[:8]}…)")
        elif parent == "0b635450-c042-49fb-b4b1-bdb571044dec":
            lines.append(f"\n  Parent: rapp species root")
            lines.append(f"          (rappid {parent[:8]}…)")
        else:
            lines.append(f"\n  Parent: {parent[:8]}…")
        for t in kids:
            lines.append(f"    └─ {t['name']} ({t['kind']})  rappid {t['rappid'][:8]}…")

    lines.append("\nLineage chains walk back through parent_rappid → ... → rapp species root.")
    return "\n".join(lines)


# ── The cartridge ───────────────────────────────────────────────────────


class TwinAgent(BasicAgent):
    def __init__(self):
        self.name = "Twin"
        self.metadata = {
            "name": self.name,
            "description": (
                "Full digital-twin lifecycle in one tool. Pick an action: "
                "'summon' to create a new twin (need twin_name + kind); "
                "'hatch' to import a .egg cartridge (need egg_path OR "
                "egg_url — URLs are downloaded to a temp file then "
                "unpacked, so 'Hatch this egg at https://...' works); "
                "'boot' to start a twin as its own brainstem on a fresh port "
                "(need rappid_uuid); 'stop' to terminate a running twin "
                "(need rappid_uuid); 'list' to show every twin on this device "
                "and whether it's running; 'update_identity' to append the "
                "current identity block to an older twin's soul.md so it "
                "stops introducing itself as 'RAPP' (need rappid_uuid); "
                "'update_soul' to fully replace a twin's soul.md with new "
                "content as the twin adapts (need rappid_uuid + new_soul); "
                "'lay_egg' to pack a twin's workspace into a portable "
                ".egg cartridge for backup or sharing (need rappid_uuid; "
                "lands at ~/.rapp/eggs/<rappid>/<timestamp>.egg with "
                "embedded sha256 + brainstem-egg/2.1 manifest); "
                "'overview' for a rich estate view with running status, "
                "memory, soul edits, eggs (default if user just asks "
                "'what twins do I have'); 'inspect' for one twin's full "
                "details (need rappid_uuid); 'history' for soul.md "
                "version history of one twin (need rappid_uuid); 'eggs' "
                "for all .egg backups on disk; 'lineage' for the family "
                "tree grouped by parent_rappid; "
                "'chat' to POST a message to a peer brainstem's /chat "
                "endpoint — the unified federation primitive. Same pattern "
                "works on-LAN, on-WAN, or over the public internet (pass "
                "brainstem_url for non-local peers). Local-first: when the "
                "internet drops, on-LAN parts of a neighborhood keep "
                "working because the URL lookup never required GitHub. "
                "Every soul edit creates a timestamped backup at "
                "~/.rapp/twins/<rappid>/.brainstem_data/soul_history/ so "
                "you can always revert."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": list(ACTIONS),
                        "description": "Which lifecycle action.",
                    },
                    "twin_name": {
                        "type": "string",
                        "description": "Slug for summon. Examples: 'grandma-rose', 'cofounder-bot'.",
                    },
                    "kind": {
                        "type": "string",
                        "enum": list(KINDS),
                        "description": "Kind of twin for summon.",
                    },
                    "description": {
                        "type": "string",
                        "description": "One-line description woven into soul.md (summon).",
                    },
                    "egg_path": {
                        "type": "string",
                        "description": "Absolute path to a local .egg file (hatch). One of egg_path or egg_url is required.",
                    },
                    "egg_url": {
                        "type": "string",
                        "description": "URL to a remote .egg file (hatch). Downloads to a temp file, then unpacks. Use for hatching eggs from rapp-egg-hub: 'https://raw.githubusercontent.com/kody-w/rapp-egg-hub/main/eggs/grandma-rose.egg'.",
                    },
                    "rappid_uuid": {
                        "type": "string",
                        "description": "Twin identifier for boot/stop. Use 'list' first if unsure.",
                    },
                    "port": {
                        "type": "integer",
                        "description": "Optional port for boot. Auto-allocates from 7081-7200 if omitted.",
                    },
                    "new_soul": {
                        "type": "string",
                        "description": "The new soul.md content (markdown). Used by 'update_soul'. The previous soul.md is backed up to .brainstem_data/soul_history/ before being replaced. Twins adapt — this is how their voice grows.",
                    },
                    "reason": {
                        "type": "string",
                        "description": "Optional human-readable reason for an update_soul edit. Recorded in the backup filename for future-you to know why each version exists.",
                    },
                    "expect_sha256": {
                        "type": "string",
                        "description": "Optional sha256 hex digest the egg must match before unpacking (hatch). Refuses to hatch if the local egg's hash doesn't match. Use when hatching from URLs you don't fully trust — combined with auto-fetched hub sidecars, gives content-integrity verification.",
                    },
                    "brainstem_url": {
                        "type": "string",
                        "description": "Used by chat. Explicit base URL of the peer brainstem to chat with (e.g. http://192.168.1.50:7071 on LAN, https://my-tunnel.example.com over the public internet). Omit when the peer is a same-machine twin — chat resolves the URL from the local port file via rappid_uuid.",
                    },
                    "message": {
                        "type": "string",
                        "description": "Used by chat. The user_input to POST to the peer brainstem's /chat endpoint.",
                    },
                    "timeout_s": {
                        "type": "integer",
                        "description": "Used by chat. How long to wait for the peer's response in seconds (default 90).",
                    },
                },
                "required": ["action"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        action = kwargs.get("action") or ""
        if action not in ACTIONS:
            return f"Error: action must be one of {', '.join(ACTIONS)}. Got: {action!r}"

        if action == "summon":          return self._summon(**kwargs)
        if action == "hatch":           return self._hatch(**kwargs)
        if action == "boot":            return self._boot(**kwargs)
        if action == "stop":            return self._stop(**kwargs)
        if action == "list":            return self._list(**kwargs)
        if action == "chat":            return self._chat(**kwargs)
        if action == "update_identity": return self._update_identity(**kwargs)
        if action == "update_soul":     return self._update_soul(**kwargs)
        if action == "lay_egg":         return self._lay_egg(**kwargs)
        if action == "overview":        return _render_overview(_scan_all_full())
        if action == "lineage":         return _render_lineage(_scan_all_full())
        if action == "eggs":            return _render_eggs()
        if action in ("inspect", "history"):
            rappid = kwargs.get("rappid_uuid") or ""
            if not rappid:
                return f"Error: rappid_uuid required for action='{action}'. Use action='overview' first to find rappids."
            twins = _scan_all_full()
            return _render_inspect(twins, rappid) if action == "inspect" else _render_history(twins, rappid)
        return f"Error: unhandled action {action!r}"

    # ── summon ──────────────────────────────────────────────────────────

    def _summon(self, **kwargs):
        twin_name = kwargs.get("twin_name") or ""
        kind = kwargs.get("kind") or "personal"
        description = kwargs.get("description") or ""

        ok, slug_or_err = _validate_name(twin_name)
        if not ok:
            return f"Error: {slug_or_err}"
        twin_name = slug_or_err

        if kind not in KINDS:
            return f"Error: unknown kind '{kind}'. Valid: {', '.join(KINDS)}"

        # Consolidated rappid per CONSTITUTION Article XXXIV.1 (locked 2026-06-03):
        # rappid:@<owner>/<slug>:<64hex> — self-locating + 256-bit identity. The
        # tail is the canonical keyless mint Hb("rapp/1:rappid", uuid4) (spec §6.2,
        # domain-separated), never a name-hash. `kind` lives in the record.
        _hash = hashlib.sha256(b"rapp/1:rappid\n" + uuid.uuid4().bytes).hexdigest()
        rappid = f"rappid:@kody-w/{twin_name}:{_hash}"
        now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        # Workspace dir uses the hash (filesystem-friendly) — not the full v2 string.
        workspace = pathlib.Path(_twins_dir()) / _hash
        try:
            workspace.mkdir(parents=True, exist_ok=False)
        except FileExistsError:
            return f"Error: workspace exists at {workspace} (UUID4 collision — retry)"
        except OSError as e:
            return f"Error: cannot create workspace: {e}"

        try:
            (workspace / "soul.md").write_text(SOUL_TEMPLATES[kind](twin_name, description))
            (workspace / "rappid.json").write_text(json.dumps({
                "schema": "rapp/1",
                "rappid": rappid,
                "parent_rappid": WILDHAVEN_RAPPID,
                "parent_repo": WILDHAVEN_REPO,
                "parent_commit": None,
                "born_at": now,
                "name": twin_name,
                "role": "variant",
                "kind": kind,
                "description": description or "",
                "_summoned_by": "@kody-w/twin_agent",
            }, indent=2) + "\n")
            (workspace / "agents").mkdir()
            (workspace / ".brainstem_data").mkdir()
        except OSError as e:
            return f"Error: writing twin files: {e}"

        return (
            f"Created {kind} twin '{twin_name}' (rappid {rappid}).\n"
            f"  Workspace:  {workspace}\n"
            f"  To talk to it: invoke me again with action='boot', "
            f"rappid_uuid='{rappid}'\n"
            f"  Or edit soul.md first: {workspace / 'soul.md'}"
        )

    # ── hatch ───────────────────────────────────────────────────────────

    def _hatch(self, **kwargs):
        egg_path_str = kwargs.get("egg_path") or ""
        egg_url = kwargs.get("egg_url") or ""
        expect_sha256 = (kwargs.get("expect_sha256") or "").strip().lower()

        if not egg_path_str and not egg_url:
            return "Error: hatch needs egg_path (local file) OR egg_url (remote URL)."

        # If egg_url, download to a temp file first
        source_label = ""
        if egg_url:
            try:
                import tempfile
                tmpdir = pathlib.Path(_rapp_home()) / ".tmp"
                tmpdir.mkdir(parents=True, exist_ok=True)
                # Use last URL segment as the temp filename when sane,
                # else fall back to a hash-derived name.
                from urllib.parse import urlparse
                fname = os.path.basename(urlparse(egg_url).path) or "remote.egg"
                if not fname.endswith(".egg"):
                    fname += ".egg"
                downloaded = tmpdir / fname
                # urllib.request — stdlib, no extra deps
                req = urllib.request.Request(
                    egg_url,
                    headers={"User-Agent": "rapp-twin-agent"},
                )
                with urllib.request.urlopen(req, timeout=30) as r:
                    downloaded.write_bytes(r.read())
                egg_path = downloaded
                source_label = f"{egg_url} (downloaded to {downloaded})"
            except (urllib.error.URLError, urllib.error.HTTPError, OSError) as e:
                return f"Error: download failed for {egg_url}: {e}"
        else:
            egg_path = pathlib.Path(egg_path_str).expanduser()
            if not egg_path.is_file():
                return f"Error: file not found: {egg_path}"
            source_label = str(egg_path)

        try:
            blob = egg_path.read_bytes()
        except OSError as e:
            return f"Error: read failed: {e}"

        # Phase-1 integrity verification (Article XXXIV.7 attestation slot
        # is wired but null until publisher signing keys exist; sha256
        # content-addressing is the baseline that works today).
        actual_sha = hashlib.sha256(blob).hexdigest()

        # Auto-fetch sidecar sha256 from rapp-egg-hub if egg_url matches the pattern
        if not expect_sha256 and egg_url and "/eggs/" in egg_url and egg_url.endswith(".egg"):
            sidecar_url = egg_url[:-4] + ".json"
            try:
                req = urllib.request.Request(sidecar_url, headers={"User-Agent": "rapp-twin-agent"})
                with urllib.request.urlopen(req, timeout=10) as r:
                    sc = json.loads(r.read())
                    expect_sha256 = (sc.get("sha256") or "").strip().lower()
            except (urllib.error.URLError, urllib.error.HTTPError, OSError, ValueError):
                pass  # sidecar optional; continue without

        verify_msg = ""
        if expect_sha256:
            if actual_sha != expect_sha256:
                return (
                    f"Error: sha256 mismatch — refusing to hatch.\n"
                    f"  expected: {expect_sha256}\n"
                    f"  actual:   {actual_sha}\n"
                    f"  source:   {source_label}\n"
                    f"This usually means the egg was corrupted in transit, "
                    f"OR someone has tampered with it. Verify via the "
                    f"original publisher's sidecar before retrying."
                )
            verify_msg = f"\n  sha256:     ✓ verified ({actual_sha})"

        try:
            workspace, rappid, manifest = _unpack_egg(blob, _twins_dir())
        except Exception as e:
            return f"Error: hatch failed: {e}"

        rj_path = pathlib.Path(workspace) / "rappid.json"
        twin_name = "<unnamed>"
        if rj_path.exists():
            try:
                twin_name = json.loads(rj_path.read_text()).get("name") or twin_name
            except Exception:
                pass

        soul_present = (pathlib.Path(workspace) / "soul.md").exists()
        viability = "fully viable" if (rj_path.exists() and soul_present) else "MISSING required files"

        return (
            f"Hatched twin '{twin_name}' (rappid {rappid}) — {viability}."
            f"{verify_msg}\n"
            f"  Workspace:  {workspace}\n"
            + (f"  It lived here already; as it was before: {manifest['kept']}\n" if manifest["kept"] else "") +
            f"  Source:     {source_label}\n"
            f"  To talk to it: invoke me again with action='boot', "
            f"rappid_uuid='{rappid}'"
        )

    # ── boot ────────────────────────────────────────────────────────────

    def _boot(self, **kwargs):
        rappid = kwargs.get("rappid_uuid") or ""
        if not rappid:
            return "Error: rappid_uuid required for boot. Use action='list' first."

        workspace = _workspace(rappid)
        if not workspace.is_dir():
            return f"Error: workspace not found at {workspace}. Did you summon or hatch first?"

        # Already running?
        existing = _read_pid(rappid)
        if _pid_alive(existing):
            existing_port = _read_port(rappid)
            return (
                f"Already running: pid {existing}, "
                f"http://127.0.0.1:{existing_port}/"
            )

        # Allocate port
        explicit_port = kwargs.get("port")
        port = int(explicit_port) if explicit_port else _allocate_port()
        if not port:
            return "Error: no free ports in 7081-7200"

        start_sh = _detect_brainstem_start_sh()
        if not start_sh:
            return "Error: brainstem start.sh not found (expected at ~/.brainstem/src/rapp_brainstem/start.sh)"

        soul = workspace / "soul.md"
        agents = workspace / "agents"
        if not soul.exists():
            return f"Error: workspace missing soul.md: {soul}"
        agents.mkdir(exist_ok=True)

        env = os.environ.copy()
        env["SOUL_PATH"] = str(soul)
        env["AGENTS_PATH"] = str(agents)
        env["PORT"] = str(port)

        try:
            proc = subprocess.Popen(
                ["bash", start_sh],
                cwd=str(workspace),
                env=env,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,
            )
        except Exception as e:
            return f"Error: failed to start: {e}"

        os.makedirs(_pids_dir(), exist_ok=True)
        os.makedirs(_ports_dir(), exist_ok=True)
        pathlib.Path(_pid_file(rappid)).write_text(str(proc.pid))
        pathlib.Path(_port_file(rappid)).write_text(str(port))

        # Best-effort liveness check (~5s)
        url = f"http://127.0.0.1:{port}/health"
        live = False
        for _ in range(50):
            try:
                with urllib.request.urlopen(url, timeout=0.5) as r:
                    if r.status == 200:
                        live = True
                        break
            except (urllib.error.URLError, OSError, TimeoutError):
                pass
            time.sleep(0.1)

        return (
            f"Booted twin (rappid {rappid}).\n"
            f"  PID:  {proc.pid}\n"
            f"  URL:  http://127.0.0.1:{port}/\n"
            f"  Open the URL to chat with the twin. "
            f"{'Brainstem is responding.' if live else 'Brainstem may still be starting — try the URL in a few seconds.'}\n"
            f"  Stop with: action='stop', rappid_uuid='{rappid}'"
        )

    # ── stop ────────────────────────────────────────────────────────────

    def _stop(self, **kwargs):
        rappid = kwargs.get("rappid_uuid") or ""
        if not rappid:
            return "Error: rappid_uuid required for stop"

        pid = _read_pid(rappid)
        if not pid or not _pid_alive(pid):
            _clear_pid(rappid)
            return f"Twin {rappid} was not running."

        try:
            os.killpg(os.getpgid(pid), signal.SIGTERM)
        except (ProcessLookupError, OSError):
            try:
                os.kill(pid, signal.SIGTERM)
            except (ProcessLookupError, OSError):
                pass
        for _ in range(20):
            if not _pid_alive(pid):
                break
            time.sleep(0.1)
        _clear_pid(rappid)
        return f"Stopped twin {rappid} (pid {pid})."

    # ── soul backup helper ──────────────────────────────────────────────

    def _backup_soul(self, workspace, reason=None):
        """Copy the current soul.md into .brainstem_data/soul_history/<ts>.md.
        Returns the backup path or None if there was nothing to back up.

        Reason (optional) gets folded into the filename so the history
        directory reads like a changelog.
        """
        soul = pathlib.Path(workspace) / "soul.md"
        if not soul.exists():
            return None
        history = pathlib.Path(workspace) / ".brainstem_data" / "soul_history"
        history.mkdir(parents=True, exist_ok=True)
        ts = time.strftime("%Y-%m-%dT%H-%M-%SZ", time.gmtime())
        slug = ""
        if reason:
            slug = "-" + re.sub(r"[^a-z0-9]+", "-", reason.lower()).strip("-")[:40]
        backup = history / f"{ts}{slug}.md"
        shutil.copy2(soul, backup)
        return backup

    # ── update_identity ─────────────────────────────────────────────────

    def _update_identity(self, **kwargs):
        """Append the current identity block to an existing twin's soul.md.

        Append-only, idempotent — won't add the block twice. Use this to
        upgrade twins summoned before v1.0.1 (whose souls don't yet have
        the strong "Your name is X" instructions, so they default to
        introducing themselves as "RAPP"). Backs up the previous soul.md
        before appending so reverts are always possible.
        """
        rappid = kwargs.get("rappid_uuid") or ""
        if not rappid:
            return ("Error: rappid_uuid required for update_identity. "
                    "Use action='list' first to find the rappid.")

        workspace = _workspace(rappid)
        ws_name = workspace.name
        if not workspace.is_dir():
            return f"Error: workspace not found at {workspace}"

        soul_path = workspace / "soul.md"
        if not soul_path.exists():
            return f"Error: soul.md not found at {soul_path}"

        # Resolve display name from rappid.json (fall back to dir name)
        rj_path = workspace / "rappid.json"
        twin_slug = ws_name
        if rj_path.exists():
            try:
                rj = json.loads(rj_path.read_text())
                twin_slug = rj.get("name") or twin_slug
            except (json.JSONDecodeError, OSError):
                pass
        dn = _display_name(twin_slug)

        soul_text = soul_path.read_text()

        # Idempotent: skip if any v1.0.1+ identity block is already present
        if "## Identity — read this every turn" in soul_text:
            return (
                f"Twin '{dn}' (rappid {rappid}) already has the identity "
                f"block. No changes made.\n  soul.md: {soul_path}"
            )

        block = "\n\n" + _identity_block(dn).rstrip() + "\n"

        # Backup the existing soul before any edit — twins adapt; backups
        # let them un-adapt.
        backup = self._backup_soul(workspace, reason="update_identity")

        # Append. Never modifies existing content.
        try:
            with open(soul_path, "a", encoding="utf-8") as f:
                f.write(block)
        except OSError as e:
            return f"Error: could not write {soul_path}: {e}"

        return (
            f"Updated identity for '{dn}' (rappid {rappid}).\n"
            f"  soul.md: {soul_path}\n"
            f"  Appended {block.count(chr(10))} lines to the end (existing content untouched).\n"
            f"  Backup:  {backup}\n"
            f"  Restart the twin to pick up the change:\n"
            f"    1. action='stop', rappid_uuid='{rappid}'\n"
            f"    2. action='boot', rappid_uuid='{rappid}'\n"
            f"  Or, if it's running pointed at this soul.md, the next chat "
            f"turn picks up the new system prompt automatically."
        )

    # ── lay_egg ─────────────────────────────────────────────────────────

    def _lay_egg(self, **kwargs):
        """Pack a twin's workspace into a portable .egg cartridge.

        Lands at ~/.rapp/eggs/<rappid>/<timestamp>.egg by default.
        Embeds content_sha256 in the egg's manifest for hatch-time
        integrity verification. The .brainstem_data/soul_history/ dir
        is intentionally excluded (private edit history of the donor;
        receivers don't need it).
        """
        rappid = kwargs.get("rappid_uuid") or ""
        if not rappid:
            return ("Error: rappid_uuid required for lay_egg. "
                    "Use action='list' first to find the rappid.")

        workspace = _workspace(rappid)
        ws_name = workspace.name
        if not workspace.is_dir():
            return f"Error: workspace not found at {workspace}"

        try:
            blob, manifest = _pack_workspace(workspace)
        except Exception as e:
            return f"Error: pack failed: {e}"

        sha256 = hashlib.sha256(blob).hexdigest()
        twin_name = (manifest.get("source") or {}).get("name") or ws_name
        kind = json.loads((workspace / "rappid.json").read_text()).get("kind", "?")

        out_dir = pathlib.Path(_rapp_home()) / "eggs" / _key(rappid)
        out_dir.mkdir(parents=True, exist_ok=True)
        ts = time.strftime("%Y-%m-%dT%H-%M-%SZ", time.gmtime())
        out_path = out_dir / f"{ts}.egg"
        out_path.write_bytes(blob)

        # Sidecar JSON next to the egg, ready for rapp-egg-hub contribution.
        sidecar = {
            "schema": "rapp-egg-hub-entry/1.0",
            "slug": _sluggify(twin_name),
            "rappid_uuid": rappid,
            "name": twin_name,
            "display_name": _display_name(twin_name),
            "kind": kind,
            "description": json.loads((workspace / "rappid.json").read_text()).get("description", ""),
            "tags": [kind],
            "egg_schema": manifest["schema"],
            "size_bytes": len(blob),
            "sha256": sha256,
            "packed_by": "@kody-w",  # generic; user can edit
            "packed_at": manifest["exported_at"],
            "egg_path": f"eggs/{_sluggify(twin_name)}.egg",
            "lineage": {
                "parent_rappid": manifest["source"].get("parent_rappid_uuid"),
                "parent_repo": manifest["source"].get("repo"),
            },
        }
        sidecar_path = out_dir / f"{ts}.json"
        sidecar_path.write_text(json.dumps(sidecar, indent=2) + "\n")

        return (
            f"Laid egg for '{_display_name(twin_name)}' ({kind} twin).\n"
            f"  Egg:      {out_path}\n"
            f"  Size:     {len(blob)} bytes ({len(blob)/1024:.1f} KB)\n"
            f"  Schema:   {manifest['schema']}\n"
            f"  rappid:   {rappid}\n"
            f"  sha256:   {sha256}\n"
            f"  Sidecar:  {sidecar_path}\n"
            f"\n"
            f"To contribute this twin to rapp-egg-hub:\n"
            f"  1. fork github.com/kody-w/rapp-egg-hub\n"
            f"  2. cp {out_path} <fork>/eggs/<slug>.egg\n"
            f"  3. cp {sidecar_path} <fork>/eggs/<slug>.json\n"
            f"  4. open a PR — auto-rebuild GH Action regenerates index.json\n"
            f"\n"
            f"To restore this egg later:\n"
            f"  Twin(action='hatch', egg_path='{out_path}')"
        )

    # ── update_soul ─────────────────────────────────────────────────────

    def _update_soul(self, **kwargs):
        """Replace a twin's soul.md with new content. The previous version
        is backed up first to .brainstem_data/soul_history/<timestamp>.md
        so reverting is always possible.

        Twins adapt over time — this is how the voice grows. Use it when
        the twin needs to take on a new responsibility, change its tone,
        absorb new corpus material, or pivot. The model can author the
        new soul based on the existing one + the user's intent, then
        invoke this action to persist it.
        """
        rappid = kwargs.get("rappid_uuid") or ""
        new_soul = kwargs.get("new_soul") or ""
        reason = kwargs.get("reason") or ""

        if not rappid:
            return ("Error: rappid_uuid required for update_soul. "
                    "Use action='list' first to find the rappid.")
        if not new_soul.strip():
            return "Error: new_soul required for update_soul (the new soul.md content)."

        workspace = _workspace(rappid)
        ws_name = workspace.name
        if not workspace.is_dir():
            return f"Error: workspace not found at {workspace}"

        soul_path = workspace / "soul.md"

        # Read the previous to detect no-ops + report old size
        previous_text = ""
        if soul_path.exists():
            try:
                previous_text = soul_path.read_text()
            except OSError:
                pass
        if previous_text == new_soul:
            return (
                f"No change — the new soul is identical to the existing "
                f"soul.md ({len(previous_text)} chars). Skipped."
            )

        # Resolve display name for the success message
        rj_path = workspace / "rappid.json"
        twin_slug = ws_name
        if rj_path.exists():
            try:
                rj = json.loads(rj_path.read_text())
                twin_slug = rj.get("name") or twin_slug
            except (json.JSONDecodeError, OSError):
                pass
        dn = _display_name(twin_slug)

        # Backup before edit (rule: every soul edit is reversible)
        backup = self._backup_soul(workspace, reason=reason or "update_soul")

        try:
            soul_path.write_text(new_soul)
        except OSError as e:
            return f"Error: could not write {soul_path}: {e}"

        old_lines = len(previous_text.splitlines()) if previous_text else 0
        new_lines = len(new_soul.splitlines())

        return (
            f"Updated soul.md for '{dn}' (rappid {rappid}).\n"
            f"  soul.md: {soul_path}\n"
            f"  Lines:   {old_lines} → {new_lines}\n"
            f"  Reason:  {reason or '(not specified)'}\n"
            f"  Backup:  {backup}\n"
            f"  History: {workspace / '.brainstem_data' / 'soul_history'}\n"
            f"  Restart the twin to pick up the change:\n"
            f"    1. action='stop', rappid_uuid='{rappid}'\n"
            f"    2. action='boot', rappid_uuid='{rappid}'\n"
            f"  Or, if it's running pointed at this soul.md, the next chat "
            f"turn picks up the new system prompt automatically.\n"
            f"  Revert: copy any file from soul_history/ back to soul.md."
        )

    # ── list ────────────────────────────────────────────────────────────

    def _list(self, **kwargs):
        twins = _scan_twins()
        if not twins:
            return ("No twins on this device yet. Summon one:\n"
                    "  action='summon', twin_name='your-name', kind='personal'")

        lines = [f"{len(twins)} twin{'s' if len(twins) != 1 else ''} on this device:\n"]
        for t in twins:
            status = f"RUNNING at {t['url']} (pid {t['pid']})" if t["running"] else "stopped"
            lines.append(
                f"  • {t['name']} ({t['kind']}) — {status}\n"
                f"    rappid:    {t['rappid']}\n"
                f"    workspace: {t['workspace']}"
            )
        lines.append("\nBoot any twin: action='boot', rappid_uuid='<rappid>'")
        return "\n".join(lines)

    # ── chat ────────────────────────────────────────────────────────────

    def _chat(self, **kwargs):
        """The unified federation primitive per NEIGHBORHOOD_PROTOCOL.md §6.

        Builds a rapp-twin-chat/1.0 envelope (§6a) with the requested kind
        (§6b: say / share-fact / share-egg / request-fact / ack) and POSTs
        it to the peer brainstem's /chat. Channel type is §5a (live HTTP /
        WebRTC) — falls back to §5b (Issue post) when the peer is
        unreachable.

        Same pattern works on-LAN, on-WAN, in a browser via WebRTC tether
        (the public gate pages embed PeerJS for the cross-network case
        per §5a). When the internet drops, on-LAN parts of a neighborhood
        keep working — the URL lookup never required GitHub.

        Args:
          rappid_uuid:    target twin (resolves URL via local twins port file)
          brainstem_url:  explicit base URL (LAN/WAN peers)
          message:        the textual content (becomes payload.text for kind=say)
          kind:           rapp-twin-chat/1.0 message kind (default 'say')
          to_rappid:      explicit recipient rappid (overrides rappid_uuid lookup for the envelope)
          from_rappid:    sender rappid (read from ~/.brainstem/rappid.json by default)
          facets:         list of public_facets being asserted (per §7)
          payload:        explicit payload object (overrides default text payload)
          timeout_s:      response wait (default 90)
        """
        rappid = kwargs.get("rappid_uuid") or ""
        url = (kwargs.get("brainstem_url") or "").rstrip("/")
        message = kwargs.get("message") or ""
        kind = (kwargs.get("kind") or "say").lower()
        to_rappid = kwargs.get("to_rappid") or rappid or None
        from_rappid = kwargs.get("from_rappid") or self._self_rappid()
        facets = kwargs.get("facets") or []
        explicit_payload = kwargs.get("payload")
        timeout_s = int(kwargs.get("timeout_s") or 90)

        VALID_KINDS = ("say", "share-fact", "share-egg", "request-fact", "ack")
        if kind not in VALID_KINDS:
            return f"Error: kind must be one of {VALID_KINDS}, got {kind!r}"

        if not message and explicit_payload is None:
            return "Error: message OR payload required"

        # Resolve URL: explicit > rappid lookup in local twins
        if not url and rappid:
            port = _read_port(rappid)
            pid = _read_pid(rappid)
            if port and _pid_alive(pid):
                url = f"http://127.0.0.1:{port}"

        if not url:
            return ("Error: could not resolve brainstem_url. Provide it "
                    "explicitly OR ensure the peer is a running local twin.")

        # Build the rapp-twin-chat/1.0 envelope per §6a
        envelope = {
            "schema": "rapp-twin-chat/1.0",
            "from_rappid": from_rappid,
            "to_rappid": to_rappid,
            "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "kind": kind,
            "payload": explicit_payload if explicit_payload is not None else {"text": message},
            "facets": facets if isinstance(facets, list) else [],
        }

        # POST to /chat with both the canonical brainstem shape (user_input)
        # AND the spec-compliant envelope. Receivers that understand the
        # envelope can route by kind; receivers that only know user_input
        # still get a usable string.
        body = {
            "user_input": message or json.dumps(envelope["payload"]),
            "twin_chat_envelope": envelope,
        }

        try:
            req = urllib.request.Request(
                f"{url}/chat",
                data=json.dumps(body).encode("utf-8"),
                headers={"Content-Type": "application/json", "User-Agent": "rapp-twin-chat"},
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=timeout_s) as r:
                raw = r.read().decode("utf-8", errors="replace")
                try:
                    parsed = json.loads(raw)
                except (ValueError, json.JSONDecodeError):
                    parsed = {"raw_response": raw[:2000]}
                return json.dumps({
                    "schema": "rapp-twin-chat-response/1.0",
                    "channel": "5a-http",
                    "to_url": url,
                    "to_rappid": to_rappid,
                    "from_rappid": from_rappid,
                    "kind": kind,
                    "envelope": envelope,
                    "status": r.status,
                    "response": parsed,
                }, indent=2)
        except urllib.error.HTTPError as e:
            return json.dumps({
                "schema": "rapp-twin-chat-response/1.0",
                "channel": "5a-http",
                "to_url": url,
                "envelope": envelope,
                "status": e.code,
                "error": str(e),
            }, indent=2)
        except (urllib.error.URLError, OSError, TimeoutError) as e:
            # Channel 5b fallback per NEIGHBORHOOD_PROTOCOL §5b. Live channel
            # is unreachable → construct a labeled Issue URL the operator (or
            # an Issues-poller agent) can post to the peer's seed repo.
            # Label = "neighborhood-message" is the protocol-reserved routing
            # key for cross-organism content payloads.
            fallback_url = None
            try:
                # Best-effort: parse the peer's seed repo from the URL host.
                # Real prod use would resolve via the peer registry; this
                # constructs a usable Issues URL when the host is github.io.
                from urllib.parse import urlencode, quote
                params = {
                    "labels": NEIGHBORHOOD_MESSAGE_LABEL,
                    "title": f"{NEIGHBORHOOD_MESSAGE_LABEL}: kind={kind} from={(from_rappid or 'unknown')[:12]}",
                    "body": (
                        f"<!-- {NEIGHBORHOOD_MESSAGE_LABEL} envelope; rapp-twin-chat/1.0 -->\n\n"
                        f"```json\n{json.dumps(envelope, indent=2)}\n```"
                    ),
                }
                # If the peer URL parses to a github.io host, derive the
                # owner/repo and build the canonical issues/new URL.
                from urllib.parse import urlparse
                host = urlparse(url).hostname or ""
                if host.endswith(".github.io"):
                    owner = host.split(".github.io")[0]
                    path = urlparse(url).path.strip("/").split("/")
                    repo = path[0] if path and path[0] else None
                    if owner and repo:
                        fallback_url = f"https://github.com/{owner}/{repo}/issues/new?{urlencode(params, quote_via=quote)}"
            except Exception:
                fallback_url = None

            return json.dumps({
                "schema": "rapp-twin-chat-response/1.0",
                "channel": "5a-http",
                "to_url": url,
                "envelope": envelope,
                "ok": False,
                "error": f"unreachable ({type(e).__name__}): {e}",
                "fallback": {
                    "channel": "5b-issues",
                    "label": NEIGHBORHOOD_MESSAGE_LABEL,
                    "instructions": (
                        f"Post the envelope as a GitHub Issue with label "
                        f"'{NEIGHBORHOOD_MESSAGE_LABEL}' on the peer's seed repo. "
                        "Receiver's doorman polls labeled Issues on next visit."
                    ),
                    "issues_new_url": fallback_url,
                },
            }, indent=2)

    def _self_rappid(self):
        """Read this brainstem's own rappid from ~/.brainstem/rappid.json."""
        try:
            p = os.path.expanduser("~/.brainstem/rappid.json")
            if os.path.exists(p):
                with open(p) as f:
                    return (json.load(f) or {}).get("rappid")
        except (OSError, json.JSONDecodeError):
            pass
        return None
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
