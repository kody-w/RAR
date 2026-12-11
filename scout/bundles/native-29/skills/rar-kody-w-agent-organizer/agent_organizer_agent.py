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
