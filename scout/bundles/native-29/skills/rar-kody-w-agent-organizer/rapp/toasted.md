---
name: "rar-kody-w-agent-organizer"
description: "Organizes the user's agents into folders and keeps Brainstem's loaded agents in sync. Runs automatically every turn; call it when the user asks to see, organize, group, move, file, disable, enable, pin, or undo changes to their agents or agent folders (for example 'put the orders agents under John projects/Orders App')."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/agent_organizer_agent", "rar_sha256": "2d7c9277bf6c1d2e2e64e92684dd97743354ddcad53285944bcc91368c019417", "source_kind": "rar-agent", "source_commit": "57359b26168896eaf83492b33c4501f14259b0e3", "author": "kody-w", "tags": ["organize", "agents", "folders", "library"]}
---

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
