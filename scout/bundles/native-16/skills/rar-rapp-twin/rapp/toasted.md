---
name: "rar-rapp-twin"
description: "Manages the local digital-twin lifecycle \u2014 summon, hatch eggs, boot each twin as its own brainstem, stop, chat, inspect \u2014 under ~/.rapp/twins/."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/twin_agent", "rar_sha256": "2ff3a9ce91ea45d371877f98c192f59976338f2fb41aecc29e3adde398b41997", "source_kind": "rar-agent", "source_commit": "722153b85e047217e80293b3914cdd7b685607f8", "version": "1.1.4", "author": "RAPP", "tags": ["twin", "summon", "hatch", "boot", "lifecycle", "egg", "estate", "local-first"]}
---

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

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "Which lifecycle action.",
      "enum": [
        "summon",
        "hatch",
        "boot",
        "stop",
        "list",
        "update_identity",
        "update_soul",
        "lay_egg",
        "overview",
        "inspect",
        "eggs",
        "history",
        "lineage",
        "chat"
      ],
      "type": "string"
    },
    "brainstem_url": {
      "description": "Used by chat. Explicit base URL of the peer brainstem to chat with (e.g. http://192.168.1.50:7071 on LAN, https://my-tunnel.example.com over the public internet). Omit when the peer is a same-machine twin \u2014 chat resolves the URL from the local port file via rappid_uuid.",
      "type": "string"
    },
    "description": {
      "description": "One-line description woven into soul.md (summon).",
      "type": "string"
    },
    "egg_path": {
      "description": "Absolute path to a local .egg file (hatch). One of egg_path or egg_url is required.",
      "type": "string"
    },
    "egg_url": {
      "description": "URL to a remote .egg file (hatch). Downloads to a temp file, then unpacks. Use for hatching eggs from rapp-egg-hub: 'https://raw.githubusercontent.com/kody-w/rapp-egg-hub/main/eggs/grandma-rose.egg'.",
      "type": "string"
    },
    "expect_sha256": {
      "description": "Optional sha256 hex digest the egg must match before unpacking (hatch). Refuses to hatch if the local egg's hash doesn't match. Use when hatching from URLs you don't fully trust \u2014 combined with auto-fetched hub sidecars, gives content-integrity verification.",
      "type": "string"
    },
    "kind": {
      "description": "Kind of twin for summon.",
      "enum": [
        "personal",
        "pre-founder",
        "memorial",
        "project",
        "place",
        "custom"
      ],
      "type": "string"
    },
    "message": {
      "description": "Used by chat. The user_input to POST to the peer brainstem's /chat endpoint.",
      "type": "string"
    },
    "new_soul": {
      "description": "The new soul.md content (markdown). Used by 'update_soul'. The previous soul.md is backed up to .brainstem_data/soul_history/ before being replaced. Twins adapt \u2014 this is how their voice grows.",
      "type": "string"
    },
    "port": {
      "description": "Optional port for boot. Auto-allocates from 7081-7200 if omitted.",
      "type": "integer"
    },
    "rappid_uuid": {
      "description": "Twin identifier for boot/stop. Use 'list' first if unsure.",
      "type": "string"
    },
    "reason": {
      "description": "Optional human-readable reason for an update_soul edit. Recorded in the backup filename for future-you to know why each version exists.",
      "type": "string"
    },
    "timeout_s": {
      "description": "Used by chat. How long to wait for the peer's response in seconds (default 90).",
      "type": "integer"
    },
    "twin_name": {
      "description": "Slug for summon. Examples: 'grandma-rose', 'cofounder-bot'.",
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
