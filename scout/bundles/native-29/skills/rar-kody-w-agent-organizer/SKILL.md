---
name: "rar-kody-w-agent-organizer"
description: "Organizes the user's agents into folders and keeps Brainstem's loaded agents in sync. Runs automatically every turn; call it when the user asks to see, organize, group, move, file, disable, enable, pin, or undo changes to their agents or agent folders (for example 'put the orders agents under John projects/Orders App')."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/agent_organizer_agent", "rar_sha256": "2d7c9277bf6c1d2e2e64e92684dd97743354ddcad53285944bcc91368c019417", "source_kind": "rar-agent", "source_commit": "57359b26168896eaf83492b33c4501f14259b0e3", "author": "kody-w", "tags": ["organize", "agents", "folders", "library"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@kody-w/agent_organizer_agent`. The original RAPP
agent is preserved byte-for-byte in `agent_organizer_agent.py` and in the RCI capsule.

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

AgentOrganizer: keeps a user's agents organized in folders, automatically.

Grail loads only the flat ``AGENTS_PATH`` directory (``*_agent.py``, no
subfolders). This agent works *around* the kernel instead of changing it:

* the **library** (default ``agents/``) is what the user browses: folders per
  project, stack or category, plus ``_disabled/`` for agents that are off;
* the **active** directory (default ``.brainstem_data/active_agents/``) is a
  flat set of hardlinks to the library that ``AGENTS_PATH`` points at.

Both paths name the same file, so edits in either place are the same edit.
Every chat turn the organizer syncs the two: new agents (from LearnNew, the
UI import, or a file dropped in) are filed into a folder, folders the user
creates are loaded, broken hardlinks are repaired (newest copy wins), and
deletions or moves on either side are mirrored. Git-tracked kernel files stay
at the top of the library so kernel updates keep working.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "status shows the folder tree; move files agents into a folder; disable/enable turns agents off/on; pin keeps an agent at the top level; undo reverts the last change.",
      "enum": [
        "status",
        "sync",
        "move",
        "disable",
        "enable",
        "pin",
        "undo",
        "install"
      ],
      "type": "string"
    },
    "agents": {
      "description": "Comma-separated agent files, stems or names, e.g. 'battery' or 'orders_app_agent.py, teams_sms'.",
      "type": "string"
    },
    "folder": {
      "description": "Target folder for move, relative to the library; nested paths allowed, e.g. 'John projects/Orders App'.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_organizer_agent.py` and embedded as the fenced Python below (sha256 2d7c9277bf6c1d2e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_organizer_agent.py` first:

```bash
python3 agent_organizer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agent_organizer_agent.py   # or on stdin
python3 agent_organizer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/agent_organizer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/agent_organizer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/agent_organizer_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""AgentOrganizer: keeps a user's agents organized in folders, automatically.

Grail loads only the flat ``AGENTS_PATH`` directory (``*_agent.py``, no
subfolders). This agent works *around* the kernel instead of changing it:

* the **library** (default ``agents/``) is what the user browses: folders per
  project, stack or category, plus ``_disabled/`` for agents that are off;
* the **active** directory (default ``.brainstem_data/active_agents/``) is a
  flat set of hardlinks to the library that ``AGENTS_PATH`` points at.

Both paths name the same file, so edits in either place are the same edit.
Every chat turn the organizer syncs the two: new agents (from LearnNew, the
UI import, or a file dropped in) are filed into a folder, folders the user
creates are loaded, broken hardlinks are repaired (newest copy wins), and
deletions or moves on either side are mirrored. Git-tracked kernel files stay
at the top of the library so kernel updates keep working.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import types
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    try:
        from basic_agent import BasicAgent
    except ImportError:
        class BasicAgent:
            def __init__(self, name=None, metadata=None):
                self.name, self.metadata = name, metadata or {}

            def system_context(self):
                return None

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/agent_organizer_agent",
    "version": "1.0.0",
    "display_name": "Agent Organizer",
    "description": "Automatically files agents into folders and keeps Brainstem's flat AGENTS_PATH in sync via hardlinks.",
    "author": "kody-w",
    "tags": ["organize", "agents", "folders", "library"],
    "category": "core",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "say": ["organize my agents", "move the orders agents to John projects", "disable the battery agent"],
}

ORGANIZER_FILE = "agent_organizer_agent.py"
DISABLED_DIR = "_disabled"
INBOX = "Inbox"
SKIP_DIRS = {"experimental", "__pycache__", "node_modules"}
ALWAYS_CORE = {"basic_agent.py", ORGANIZER_FILE}
FALLBACK_KERNEL_FILES = {
    "context_memory_agent.py",
    "manage_memory_agent.py",
    "hacker_news_agent.py",
    "rar_rapp_learn_new_agent.py",
}
CATEGORY_LABELS = {"devtools": "Dev Tools", "b2b_sales": "B2B Sales", "ai": "AI"}
IGNORED_CATEGORIES = {"", "core"}
KEYWORD_GROUPS = [
    ("Device", ("battery", "disk", "port", "clipboard", "open_apps", "process", "cpu", "wifi", "screen", "device")),
    ("Productivity", ("meeting", "notes", "task", "calendar", "doc", "summar", "email", "todo", "digest", "brief", "download")),
    ("News & Info", ("news", "hacker", "quote", "weather", "research", "feed", "rss")),
    ("Dev Tools", ("repo", "git", "build", "deploy", "code", "test")),
    ("Memory & Storage", ("memory", "storage", "remember")),
    ("Agent Building", ("learn", "factory", "builder", "generator", "swarm", "rapp")),
]

# Agent modules are re-imported on every request, so shared state (the sync lock)
# lives in a stable synthetic module instead of this file's globals.
_STATE = sys.modules.setdefault("_agent_organizer_state", types.ModuleType("_agent_organizer_state"))
if not hasattr(_STATE, "lock"):
    _STATE.lock = threading.RLock()


def _stem(name):
    return name[: -len("_agent.py")] if name.endswith("_agent.py") else name[:-3]


def _same_dir(a, b):
    try:
        return os.path.samefile(a, b)
    except OSError:
        return os.path.normcase(os.path.abspath(a)) == os.path.normcase(os.path.abspath(b))


def _same_file(a, b):
    try:
        return os.path.samefile(a, b)
    except OSError:
        return False


def _same_bytes(a, b):
    try:
        return Path(a).read_bytes() == Path(b).read_bytes()
    except OSError:
        return False


def _link_or_copy(src, dst):
    """Atomically make ``dst`` the same file as ``src`` (hardlink; copy if links are unsupported)."""
    dst = Path(dst)
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_name(f".{dst.name}.{os.getpid()}.{threading.get_ident()}.tmp")
    if tmp.exists():
        tmp.unlink()
    try:
        os.link(src, tmp)
    except OSError:
        shutil.copy2(src, tmp)
    os.replace(tmp, dst)


def _manifest_field(text, field):
    match = re.search(r'["\']%s["\']\s*:\s*["\']([^"\'{}]*)["\']' % field, text)
    return match.group(1).strip() if match else ""


def _label(value):
    value = value.strip().lower()
    if value in CATEGORY_LABELS:
        return CATEGORY_LABELS[value]
    return " ".join(part.capitalize() for part in re.split(r"[_\-\s]+", value) if part)


def _default_base():
    agents_pkg = sys.modules.get("agents")
    for entry in list(getattr(agents_pkg, "__path__", []) or []):
        candidate = Path(entry).resolve().parent
        if (candidate / "brainstem.py").exists():
            return candidate
    for parent in Path(__file__).resolve().parents:
        if (parent / "brainstem.py").exists():
            return parent
    return Path.cwd()


def _resolve(base, value, default):
    if not value:
        return (base / default).resolve()
    path = Path(value).expanduser()
    return (path if path.is_absolute() else base / path).resolve()


class AgentOrganizerAgent(BasicAgent):
    def __init__(self, base=None, library=None, active=None, current_agents_path=None, env_file=None):
        self.name = "AgentOrganizer"
        self.metadata = {
            "name": self.name,
            "description": (
                "Organizes the user's agents into folders and keeps Brainstem's loaded agents in sync. "
                "Runs automatically every turn; call it when the user asks to see, organize, group, move, file, "
                "disable, enable, pin, or undo changes to their agents or agent folders "
                "(for example 'put the orders agents under John projects/Orders App')."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["status", "sync", "move", "disable", "enable", "pin", "undo", "install"],
                        "description": "status shows the folder tree; move files agents into a folder; disable/enable turns agents off/on; pin keeps an agent at the top level; undo reverts the last change.",
                    },
                    "agents": {
                        "type": "string",
                        "description": "Comma-separated agent files, stems or names, e.g. 'battery' or 'orders_app_agent.py, teams_sms'.",
                    },
                    "folder": {
                        "type": "string",
                        "description": "Target folder for move, relative to the library; nested paths allowed, e.g. 'John projects/Orders App'.",
                    },
                },
                "required": ["action"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)
        self.base = Path(base).resolve() if base else _default_base()
        self.library = _resolve(self.base, library or os.getenv("AGENT_LIBRARY_PATH"), "agents")
        self.active = _resolve(self.base, active or os.getenv("AGENT_ACTIVE_PATH"), ".brainstem_data/active_agents")
        self.current_agents_path = _resolve(self.base, current_agents_path or os.getenv("AGENTS_PATH"), "agents")
        self.env_file = Path(env_file) if env_file else self.base / ".env"
        self.state_dir = self.base / ".brainstem_data" / "agent_organizer"
        self.manifest_file = self.state_dir / "manifest.json"
        self.trash_dir = self.state_dir / "trash"

    # ── state ────────────────────────────────────────────────────────────────

    def _load_manifest(self):
        try:
            data = json.loads(self.manifest_file.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            data = {}
        data.setdefault("agents", {})
        data.setdefault("pinned", [])
        data.setdefault("journal", [])
        return data

    def _save_manifest(self, data):
        self.state_dir.mkdir(parents=True, exist_ok=True)
        data["journal"] = data["journal"][-50:]
        tmp = self.manifest_file.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, indent=2, sort_keys=True), encoding="utf-8")
        os.replace(tmp, self.manifest_file)

    def _trash(self, path):
        """Remove ``path``; keep a copy in trash unless another hardlink still holds the bytes."""
        path = Path(path)
        try:
            if path.stat().st_nlink > 1:
                path.unlink()
                return
        except OSError:
            return
        self.trash_dir.mkdir(parents=True, exist_ok=True)
        shutil.move(str(path), str(self.trash_dir / f"{int(time.time() * 1000)}_{path.name}"))

    def _rel(self, path):
        return Path(path).relative_to(self.library).as_posix()

    # ── library model ────────────────────────────────────────────────────────

    def _core_names(self, manifest):
        names = set(ALWAYS_CORE) | set(manifest.get("pinned", []))
        try:
            out = subprocess.run(
                ["git", "-C", str(self.library), "ls-files", "--", "."],
                capture_output=True, text=True, timeout=5,
            )
            tracked = {line for line in out.stdout.splitlines() if line and "/" not in line}
            names |= tracked if out.returncode == 0 else FALLBACK_KERNEL_FILES
        except (OSError, subprocess.SubprocessError):
            names |= FALLBACK_KERNEL_FILES
        return names

    def _skip_dir(self, name):
        return name.startswith(".") or name.startswith("_") or name in SKIP_DIRS

    def _scan_library(self):
        """Return ({basename: path}, conflicts) for every agent that should be active."""
        found = {}
        conflicts = []
        if not self.library.is_dir():
            return found, conflicts
        for path in sorted(self.library.glob("*.py")):
            if path.name.endswith("_agent.py"):
                found[path.name] = path
        for root, dirs, files in os.walk(self.library):
            root_path = Path(root)
            dirs[:] = sorted(d for d in dirs if not self._skip_dir(d) and not _same_dir(root_path / d, self.active))
            if root_path == self.library:
                continue
            for name in sorted(files):
                if not name.endswith("_agent.py"):
                    continue
                path = root_path / name
                if name in found:
                    if not _same_file(found[name], path):
                        conflicts.append({"file": name, "kept": self._rel(found[name]), "ignored": self._rel(path)})
                    continue
                found[name] = path
        return found, conflicts

    def _parked_inodes(self):
        """Inodes of agents parked in excluded library folders (_disabled/, experimental/, ...)."""
        parked = set()
        if not self.library.is_dir():
            return parked
        for child in self.library.iterdir():
            if child.is_dir() and self._skip_dir(child.name) and not _same_dir(child, self.active):
                for path in child.rglob("*_agent.py"):
                    try:
                        st = path.stat()
                        parked.add((st.st_dev, st.st_ino))
                    except OSError:
                        pass
        return parked

    def _group_of(self, path):
        rel = Path(path).relative_to(self.library)
        return rel.parent.as_posix() if len(rel.parts) > 1 else ""

    def _classify(self, path, known):
        """Pick a library folder for a new agent: its stack, then manifest category, then keywords."""
        name = Path(path).name
        stem = _stem(name).split("__")[0]
        roots = [s for s in known if s != stem and stem.startswith(s + "_")]
        root = max(roots, key=len) if roots else (stem if any(s.startswith(stem + "_") for s in known if s != stem) else None)
        if root:
            root_path = known.get(root)
            group = self._group_of(root_path) if root_path and self._is_in_library(root_path) else ""
            return group or _label(root)
        try:
            text = Path(path).read_text(encoding="utf-8", errors="ignore")
        except OSError:
            text = ""
        category = _manifest_field(text, "category")
        if category.lower() not in IGNORED_CATEGORIES:
            return _label(category)
        haystack = f"{stem} {_manifest_field(text, 'description')} {_manifest_field(text, 'tags')}".lower()
        best, score = INBOX, 0
        for group, words in KEYWORD_GROUPS:
            hits = sum((2 if w in stem else 1) for w in words if w in haystack)
            if hits > score:
                best, score = group, hits
        return best

    def _is_in_library(self, path):
        try:
            Path(path).resolve().relative_to(self.library)
            return True
        except ValueError:
            return False

    def _known_stems(self, library_map, active_files):
        known = {}
        for name, path in list(active_files.items()) + list(library_map.items()):
            known[_stem(name).split("__")[0]] = path
        return known

    # ── sync ─────────────────────────────────────────────────────────────────

    def is_installed(self):
        return not _same_dir(self.library, self.current_agents_path)

    def sync(self):
        with _STATE.lock:
            if not self.is_installed():
                return {"mode": "bootstrap", "changes": []}
            return self._sync_locked()

    def _sync_locked(self):
        manifest = self._load_manifest()
        entries = manifest["agents"]
        changes = []
        self.active.mkdir(parents=True, exist_ok=True)
        core = self._core_names(manifest)

        library_map, _ = self._scan_library()
        active_files = {p.name: p for p in self.active.glob("*_agent.py")}
        known = self._known_stems(library_map, active_files)

        # Tidy: user agents sitting loose at the library top level go into a folder.
        # A rename keeps the inode, so the active hardlink stays valid.
        batch = []
        for name, path in sorted(library_map.items()):
            if path.parent != self.library or name in core:
                continue
            dest = self.library / self._classify(path, known) / name
            if dest.exists():
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            os.rename(path, dest)
            library_map[name] = dest
            batch.append({"op": "move", "from": self._rel(path), "to": self._rel(dest)})
            changes.append(f"filed {name} → {self._rel(dest.parent)}/")
        if batch:
            manifest["journal"].append(batch)

        # Mirroring UI deletions back into the library is only trusted for a few files at
        # a time; a wiped or half-rebuilt active directory must never empty the library.
        vanished = [
            n for n, p in library_map.items()
            if n not in active_files and entries.get(n, {}).get("path") == self._rel(p)
        ]
        trust_deletions = bool(active_files) and len(vanished) <= 2
        parked = self._parked_inodes()

        now = time.time()
        for name in sorted(set(library_map) | set(active_files) | set(entries)):
            lib_path = library_map.get(name)
            act_path = active_files.get(name)
            record = entries.get(name)
            if lib_path and act_path:
                changes += self._reconcile(lib_path, act_path)
            elif lib_path:
                if trust_deletions and name in vanished:
                    # It was loaded last sync and is now gone from AGENTS_PATH: deleted in the UI.
                    self._trash(lib_path)
                    entries.pop(name, None)
                    changes.append(f"removed {name} (deleted from Brainstem)")
                    continue
                _link_or_copy(lib_path, self.active / name)
                changes.append(f"loaded {self._rel(lib_path)}")
            elif act_path:
                stat = act_path.stat()
                if (stat.st_dev, stat.st_ino) in parked or (
                    record and stat.st_mtime <= record.get("synced_at", 0) + 1
                ):
                    # Removed, disabled, or moved out of the library since last sync.
                    self._trash(act_path)
                    entries.pop(name, None)
                    changes.append(f"unloaded {name}")
                    continue
                group = INBOX if name in core else self._classify(act_path, known)
                lib_path = self.library / name if name in core else self.library / group / name
                if lib_path.exists():
                    changes += self._reconcile(lib_path, act_path)
                else:
                    _link_or_copy(act_path, lib_path)
                    changes.append(f"filed new {name} → {self._rel(lib_path.parent) if lib_path.parent != self.library else 'top level'}")
                library_map[name] = lib_path
            else:
                entries.pop(name, None)
                continue
            entries[name] = {"path": self._rel(lib_path), "synced_at": now}

        basic = self.library / "basic_agent.py"
        if basic.exists() and not _same_file(basic, self.active / "basic_agent.py"):
            _link_or_copy(basic, self.active / "basic_agent.py")

        self._save_manifest(manifest)
        self._write_loaded()
        return {"mode": "organized", "changes": changes}

    def _reconcile(self, lib_path, act_path):
        if _same_file(lib_path, act_path):
            return []
        if _same_bytes(lib_path, act_path):
            try:
                _link_or_copy(lib_path, act_path)
            except OSError:
                pass
            return []
        # An atomic save (editor, UI import, LearnNew) broke the hardlink: newest wins,
        # and the older copy is kept in trash.
        newer, older = (act_path, lib_path) if act_path.stat().st_mtime > lib_path.stat().st_mtime else (lib_path, act_path)
        self.trash_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(older, self.trash_dir / f"{int(time.time() * 1000)}_{older.name}")
        _link_or_copy(newer, older)
        return [f"relinked {lib_path.name} (kept the newer copy)"]

    # ── install ──────────────────────────────────────────────────────────────

    def _env_value(self, path):
        try:
            rel = Path(path).relative_to(self.base)
            return "./" + rel.as_posix()
        except ValueError:
            return str(path)

    def _env_points_at_active(self):
        try:
            text = self.env_file.read_text(encoding="utf-8")
        except OSError:
            return False
        match = re.search(r"^AGENTS_PATH=(.*)$", text, re.M)
        return bool(match) and _same_dir(_resolve(self.base, match.group(1).strip(), "agents"), self.active)

    def install(self):
        """One-time switch: build the active directory and point AGENTS_PATH at it."""
        with _STATE.lock:
            if self.is_installed():
                return {"mode": "organized", "changes": ["already installed"]}
            if self._env_points_at_active():
                return {"mode": "restart", "changes": []}
            self.active.mkdir(parents=True, exist_ok=True)
            manifest = self._load_manifest()
            library_map, _ = self._scan_library()
            now = time.time()
            for name, path in library_map.items():
                _link_or_copy(path, self.active / name)
                manifest["agents"][name] = {"path": self._rel(path), "synced_at": now}
            basic = self.library / "basic_agent.py"
            if basic.exists():
                _link_or_copy(basic, self.active / "basic_agent.py")
            self._save_manifest(manifest)
            self._write_env({
                "AGENTS_PATH": self._env_value(self.active),
                "AGENT_LIBRARY_PATH": self._env_value(self.library),
            })
            return {"mode": "restart", "changes": [f"activated {len(library_map)} agents"]}

    def _write_env(self, values):
        try:
            lines = self.env_file.read_text(encoding="utf-8").splitlines()
        except OSError:
            lines = []
        for key, value in values.items():
            entry = f"{key}={value}"
            for i, line in enumerate(lines):
                if re.match(rf"^\s*{key}\s*=", line):
                    lines[i] = entry
                    break
            else:
                lines.append(entry)
        tmp = self.env_file.with_name(".env.organizer.tmp")
        tmp.write_text("\n".join(lines) + "\n", encoding="utf-8")
        if os.name == "posix":
            os.chmod(tmp, 0o600)
        os.replace(tmp, self.env_file)

    # ── user actions ─────────────────────────────────────────────────────────

    def _find(self, query, include_disabled=False):
        q = query.strip().lower().replace(" ", "_")
        if not q:
            return None
        candidates = []
        for root, dirs, files in os.walk(self.library):
            dirs[:] = [d for d in dirs if d == DISABLED_DIR or not self._skip_dir(d)]
            in_disabled = DISABLED_DIR in Path(root).relative_to(self.library).parts
            if in_disabled and not include_disabled:
                continue
            for name in files:
                if name.endswith("_agent.py"):
                    candidates.append(Path(root) / name)
        for matcher in (
            lambda p: p.name.lower() == q,
            lambda p: _stem(p.name).lower() == q,
            lambda p: _stem(p.name).lower() == q.removesuffix("_agent"),
            lambda p: q in p.name.lower(),
        ):
            hits = [p for p in candidates if matcher(p)]
            if len(hits) == 1:
                return hits[0]
            if hits:
                return None
        return None

    def _safe_folder(self, folder):
        parts = [p for p in re.split(r"[\\/]+", (folder or "").strip()) if p]
        if not parts or any(p in (".", "..") or p.startswith(".") or p.startswith("_") for p in parts):
            return None
        return self.library.joinpath(*parts)

    def _move_many(self, queries, dest_for, manifest, core_ok=False, include_disabled=False):
        moved, errors, batch = [], [], []
        core = self._core_names(manifest)
        for query in queries:
            path = self._find(query, include_disabled=include_disabled)
            if not path:
                errors.append(f"no unique agent matches '{query}'")
                continue
            if path.name in core and not core_ok:
                errors.append(f"{path.name} is a kernel/pinned agent and stays at the top level")
                continue
            dest = dest_for(path)
            if dest is None:
                errors.append(f"{path.name} cannot be moved there")
                continue
            if dest == path:
                continue
            if dest.exists():
                errors.append(f"{self._rel(dest)} already exists")
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            os.rename(path, dest)
            batch.append({"op": "move", "from": self._rel(path), "to": self._rel(dest)})
            moved.append(f"{path.name} → {self._rel(dest.parent) if dest.parent != self.library else 'top level'}")
        if batch:
            manifest["journal"].append(batch)
        return moved, errors

    def in_brainstem(self):
        return (self.base / "brainstem.py").is_file()

    def perform(self, **kwargs):
        if not self.in_brainstem():
            return json.dumps({"error": "Not inside a Brainstem folder, so nothing was organized or changed."})
        action = (kwargs.get("action") or "status").strip().lower()
        queries = [q.strip() for q in str(kwargs.get("agents") or "").split(",") if q.strip()]
        try:
            if action == "install":
                return json.dumps(self.install())
            if not self.is_installed():
                result = self.install()
                result["note"] = "Restart Brainstem to load agents from the organized library."
                return json.dumps(result)
            if action == "sync":
                return json.dumps(self.sync())
            if action == "status":
                result = self.sync()
                result["tree"] = self.tree()
                return json.dumps(result)
            with _STATE.lock:
                manifest = self._load_manifest()
                if action == "move":
                    folder = self._safe_folder(kwargs.get("folder"))
                    if folder is None:
                        return json.dumps({"error": "folder must be a relative path without '.', '..', or names starting with '_' or '.'"})
                    moved, errors = self._move_many(queries, lambda p: folder / p.name, manifest)
                elif action == "disable":
                    moved, errors = self._move_many(
                        queries, lambda p: self.library / DISABLED_DIR / self._rel(p), manifest)
                elif action == "enable":
                    def back(p):
                        rel = Path(self._rel(p))
                        return self.library.joinpath(*rel.parts[1:]) if rel.parts[0] == DISABLED_DIR else None
                    moved, errors = self._move_many(queries, back, manifest, include_disabled=True)
                elif action == "pin":
                    moved, errors = self._move_many(queries, lambda p: self.library / p.name, manifest)
                    for query in queries:
                        path = self._find(query)
                        if path and path.parent == self.library and path.name not in manifest["pinned"]:
                            manifest["pinned"].append(path.name)
                elif action == "undo":
                    moved, errors = self._undo(manifest), []
                else:
                    return json.dumps({"error": f"unknown action '{action}'"})
                self._save_manifest(manifest)
                result = self._sync_locked()
            result.update({"moved": moved, "errors": errors, "tree": self.tree()})
            return json.dumps(result)
        except Exception as exc:  # never break /chat over a filing problem
            return json.dumps({"error": f"{type(exc).__name__}: {exc}"})

    def _undo(self, manifest):
        if not manifest["journal"]:
            return ["nothing to undo"]
        reverted = []
        for op in reversed(manifest["journal"].pop()):
            src, dst = self.library / op["to"], self.library / op["from"]
            if src.exists() and not dst.exists():
                dst.parent.mkdir(parents=True, exist_ok=True)
                os.rename(src, dst)
                reverted.append(f"{op['to']} → {op['from']}")
                for name in [p for p in manifest.get("pinned", []) if p == dst.name and dst.parent != self.library]:
                    manifest["pinned"].remove(name)
        return reverted

    def _write_loaded(self):
        """Keep agents/LOADED.md: what Brainstem actually loads, by folder, so the folder view is never misread."""
        tree = self.tree()
        folders = tree.get("folders", {})
        total = sum(len([n for n in names if n != "basic_agent.py"]) for names in folders.values())
        lines = [
            "# Loaded agents",
            "",
            f"Brainstem loads **{total} agents** from this folder, including every folder inside it.",
            "Folders are for you; Brainstem loads them all, except `_disabled/`, `experimental/` and folders",
            "starting with `_` or `.`. The Agent Organizer keeps this file up to date; ask it to move, disable,",
            "enable, pin or undo.",
            "",
        ]
        for folder, names in folders.items():
            shown = [n for n in names if n != "basic_agent.py"]
            if not shown:
                continue
            lines.append(f"## {folder} ({len(shown)})")
            lines.extend(f"- `{n}`" for n in shown)
            lines.append("")
        if tree.get("disabled"):
            lines.append(f"## Turned off in _disabled ({len(tree['disabled'])})")
            lines.extend(f"- `{n}`" for n in tree["disabled"])
            lines.append("")
        text = "\n".join(lines)
        target = self.library / "LOADED.md"
        try:
            if not target.exists() or target.read_text(encoding="utf-8") != text:
                tmp = target.with_name(".LOADED.md.tmp")
                tmp.write_text(text, encoding="utf-8")
                os.replace(tmp, target)
        except OSError:
            pass

    def tree(self):
        groups = {}
        library_map, conflicts = self._scan_library()
        for name, path in library_map.items():
            groups.setdefault(self._group_of(path) or "(top level)", []).append(name)
        disabled = sorted(p.name for p in (self.library / DISABLED_DIR).rglob("*_agent.py")) if (self.library / DISABLED_DIR).is_dir() else []
        result = {"folders": {k: sorted(v) for k, v in sorted(groups.items())}}
        if disabled:
            result["disabled"] = disabled
        if conflicts:
            result["conflicts"] = conflicts
        return result

    # ── automatic hook ───────────────────────────────────────────────────────

    def system_context(self):
        if not self.in_brainstem() or os.getenv("AGENT_ORGANIZER_AUTO", "1").strip().lower() in ("0", "false", "no", "off"):
            return None
        try:
            if not self.is_installed():
                result = self.install()
                return (
                    "<agent_organizer>Agent folders are set up. Tell the user once: restart Brainstem "
                    "so it loads agents from the organized library (subfolders included).</agent_organizer>"
                    if result["mode"] == "restart" else None
                )
            result = self.sync()
        except Exception as exc:
            return f"<agent_organizer>Agent sync failed: {type(exc).__name__}: {exc}</agent_organizer>"
        changes = result.get("changes") or []
        if not changes:
            return None
        shown = "; ".join(changes[:8]) + (f"; +{len(changes) - 8} more" if len(changes) > 8 else "")
        return (
            f"<agent_organizer>Agent library updated automatically: {shown}. Mention it briefly if relevant; "
            "the user can ask to move, disable, enable, pin, or undo.</agent_organizer>"
        )
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
