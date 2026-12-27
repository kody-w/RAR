---
name: "rar-kody-w-install-rappter-distro"
description: "Installs the full rappter-distro over a bare kernel by fetching files from raw.githubusercontent.com with per-file sha256 verification."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/install_rappter_distro_agent", "rar_sha256": "4726c64035f3349a2a3798133b590789585ee1265c304e405b06f58251defefa", "source_kind": "rar-agent", "source_commit": "83d02905abcb28884e4e244829dbb172a4f83df7", "version": "1.0.3", "author": "Kody Wildfeuer", "tags": ["installer", "distro", "rappter", "bootstrap", "organism"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@kody-w/install_rappter_distro_agent`. The original RAPP
agent is preserved byte-for-byte in `install_rappter_distro_agent.py` and in the RCI capsule.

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

install_distro_agent.py — single-file installer for the rappter-distro.

Drop this one file into ~/.brainstem/agents/ on any grail-kernel install and
the brainstem will hot-load it on the next request. Once loaded, the LLM
(or a direct tool-call) can invoke it to pull the full rappter-distro down
over the bare kernel — organs, senses, lib/, the rich UI, the @rappter
agents — without needing a separate curl|bash step.

The agent fetches the distro file-by-file from raw.githubusercontent.com,
driven by MANIFEST.json checked into the repo root. The fetch protocol is
two phases:

    1. GET https://raw.githubusercontent.com/kody-w/rappter-distro/<branch>/MANIFEST.json
    2. for each entry in manifest["files"]:
           GET https://raw.githubusercontent.com/kody-w/rappter-distro/<branch>/<entry["src"]>
           verify sha256, write to <brainstem_home>/<entry["dst"]>

This mirrors the "rebuild estate from pure GitHub raw data" pattern
(tools/rebuild_estate.py): the install state is provably a function of
the canonical raw URLs, with no zipball/clone hop in the middle.

Same single-file is also the manifest generator. Run it from a local
checkout with `--build-manifest` and it walks LAYOUT, computes sha256
for each file, and writes MANIFEST.json. The agent does the inverse
walk at install time.

Kernel-untouched contract: never writes to brainstem.py, VERSION, or
basic_agent.py. The drift-check one-liner in MIGRATION_NOTES.md should
still pass after running this agent.

Actions:
    check    — read-only: confirms a kernel is present, reports versions.
    status   — reports what's currently installed locally.
    dry-run  — fetches the manifest + every file, verifies hashes, but
               writes nothing; returns the exact install plan.
    install  — applies the manifest. Requires confirm=True.

Stdlib only — urllib, json, hashlib, os, sys.

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `install_rappter_distro_agent.py` and embedded as the fenced Python below (sha256 4726c64035f3349a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `install_rappter_distro_agent.py` first:

```bash
python3 install_rappter_distro_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 install_rappter_distro_agent.py   # or on stdin
python3 install_rappter_distro_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/install_rappter_distro_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/install_rappter_distro_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/install_rappter_distro_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""install_distro_agent.py — single-file installer for the rappter-distro.

Drop this one file into ~/.brainstem/agents/ on any grail-kernel install and
the brainstem will hot-load it on the next request. Once loaded, the LLM
(or a direct tool-call) can invoke it to pull the full rappter-distro down
over the bare kernel — organs, senses, lib/, the rich UI, the @rappter
agents — without needing a separate curl|bash step.

The agent fetches the distro file-by-file from raw.githubusercontent.com,
driven by MANIFEST.json checked into the repo root. The fetch protocol is
two phases:

    1. GET https://raw.githubusercontent.com/kody-w/rappter-distro/<branch>/MANIFEST.json
    2. for each entry in manifest["files"]:
           GET https://raw.githubusercontent.com/kody-w/rappter-distro/<branch>/<entry["src"]>
           verify sha256, write to <brainstem_home>/<entry["dst"]>

This mirrors the "rebuild estate from pure GitHub raw data" pattern
(tools/rebuild_estate.py): the install state is provably a function of
the canonical raw URLs, with no zipball/clone hop in the middle.

Same single-file is also the manifest generator. Run it from a local
checkout with `--build-manifest` and it walks LAYOUT, computes sha256
for each file, and writes MANIFEST.json. The agent does the inverse
walk at install time.

Kernel-untouched contract: never writes to brainstem.py, VERSION, or
basic_agent.py. The drift-check one-liner in MIGRATION_NOTES.md should
still pass after running this agent.

Actions:
    check    — read-only: confirms a kernel is present, reports versions.
    status   — reports what's currently installed locally.
    dry-run  — fetches the manifest + every file, verifies hashes, but
               writes nothing; returns the exact install plan.
    install  — applies the manifest. Requires confirm=True.

Stdlib only — urllib, json, hashlib, os, sys.
"""

from __future__ import annotations

import hashlib
import json
import os
import sys
import urllib.error
import urllib.request
from typing import Callable, Optional


# ── RAR manifest (rapp-agent/1.0) ────────────────────────────────────────
#
# Read by the kody-w/RAR submission pipeline. Snake_case throughout — the
# registry enforces no-dashes. The forge derives the holo card from this
# manifest deterministically.

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/install_rappter_distro_agent",
    "version": "1.0.3",
    "display_name": "Install Rappter Distro",
    "description": (
        "Installs the full rappter-distro over a bare kernel by fetching files from raw.githubusercontent.com with per-file sha256 verification."
    ),
    "author": "Kody Wildfeuer",
    "tags": ["installer", "distro", "rappter", "bootstrap", "organism"],
    "category": "pipeline",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}


# ── BasicAgent import (with offline shim) ─────────────────────────────────
#
# When loaded by the kernel out of ~/.brainstem/agents/, agents.basic_agent
# imports cleanly. When this file is run standalone (for tests, or for the
# `python install_distro_agent.py` self-exec path), the import fails — the
# shim below keeps the module importable in both contexts.

try:
    from agents.basic_agent import BasicAgent  # type: ignore
except Exception:  # pragma: no cover — exercised by the standalone test path
    class BasicAgent:  # minimal stand-in
        def __init__(self, name=None, metadata=None):
            self.name = name or "BasicAgent"
            self.metadata = metadata or {}

        def perform(self, **kwargs):
            return "Not implemented."


# ── Configuration ────────────────────────────────────────────────────────

DISTRO_REPO = "kody-w/rappter-distro"
DEFAULT_BRANCH = "main"
USER_AGENT = "rappter-distro-installer/1.0"

# raw.githubusercontent.com base URL for the distro. Stable per Article V
# of the constitution (the install one-liner is sacred — URL shape doesn't
# move). Variant repos inherit the same shape under their own slug.
RAW_BASE = "https://raw.githubusercontent.com"

# The authoritative source-→destination map. Mirrors install.sh exactly.
# Used both for manifest-building (walking a local checkout) and for the
# source_dir test path (walking a checkout instead of network).
#
# Each entry: source pattern relative to a checkout, kind, dest relative
# to brainstem_home.
LAYOUT = [
    # kind="files":   every file in <src_dir> matching <pattern> (flat copy).
    # kind="tree":    every file under <src_dir> recursively.
    # kind="file":    a single named file.
    {"kind": "files", "src_dir": "lib",             "pattern": "*.py", "dst_dir": "utils"},
    {"kind": "files", "src_dir": "organs",          "pattern": "*.py", "dst_dir": "utils/organs"},
    {"kind": "files", "src_dir": "senses",          "pattern": "*.py", "dst_dir": "utils/senses"},
    {"kind": "tree",  "src_dir": "ui/web",                              "dst_dir": "utils/web"},
    {"kind": "file",  "src_path": "ui/index.html",                      "dst_path": "index.html"},
    {"kind": "file",  "src_path": "ui/tls_proxy.py",                    "dst_path": "tls_proxy.py"},
    {"kind": "files", "src_dir": "agents/@rappter", "pattern": "*.py", "dst_dir": "agents/@rappter"},
]

# Files the agent is forbidden from writing under any circumstance — the
# kernel-untouched contract. If a manifest entry resolves to one of these,
# the agent refuses and reports an error.
SACRED_PATHS = {
    "brainstem.py",
    "VERSION",
    "agents/basic_agent.py",
}

MANIFEST_SCHEMA = "rappter-distro-install-manifest/1.0"


# ── Path helpers ─────────────────────────────────────────────────────────
#
# Two distinct paths here, deliberately separated so the global grail
# install stays pristine while the rappter distro hatches into its own
# folder:
#
#   source_home  — where the canonical grail brainstem lives. Read-only
#                  from the agent's perspective; we copy out of it.
#                  Default: $BRAINSTEM_HOME or ~/.brainstem.
#   target_home  — where the hatched rappter organism is materialized.
#                  Created if missing; kernel files copied here, then
#                  distro files laid on top.
#                  Default: $RAPPTER_HOME or ~/.brainstem-rappter.
#
# source_home can have the kernel src either flat (~/.brainstem/brainstem.py)
# or nested (~/.brainstem/src/rapp_brainstem/brainstem.py — the layout
# rapp-installer actually produces). _discover_kernel_src() handles both.


def _default_source_home() -> str:
    return os.environ.get(
        "BRAINSTEM_HOME",
        os.path.join(os.path.expanduser("~"), ".brainstem"),
    )


def _default_target_home() -> str:
    return os.environ.get(
        "RAPPTER_HOME",
        os.path.join(os.path.expanduser("~"), ".brainstem-rappter"),
    )


def _discover_kernel_src(source_home: str) -> Optional[str]:
    """Locate the directory under `source_home` that contains brainstem.py.
    Returns the directory path, or None if the kernel isn't found."""
    candidates = [
        source_home,
        os.path.join(source_home, "src", "rapp_brainstem"),
        os.path.join(source_home, "rapp_brainstem"),
    ]
    for c in candidates:
        if os.path.isfile(os.path.join(c, "brainstem.py")):
            return c
    return None


def _verify_kernel_present(source_home: str) -> tuple[bool, str, Optional[str]]:
    """Confirm a grail kernel exists somewhere under `source_home`.
    Returns (ok, message, kernel_src_dir)."""
    kernel_src = _discover_kernel_src(source_home)
    if kernel_src is None:
        return False, (
            f"no grail brainstem found under {source_home}. "
            "install the kernel first: "
            "curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash"
        ), None
    return True, f"found grail brainstem src at {kernel_src}", kernel_src


def _read_kernel_version(kernel_src: str) -> str:
    vfile = os.path.join(kernel_src, "VERSION")
    try:
        with open(vfile, "r", encoding="utf-8") as f:
            return f.read().strip()
    except OSError:
        return "unknown"


# ── Kernel-src → target_home copy ────────────────────────────────────────

# Files / dirs we never carry across when copying the kernel src. These
# either belong to the source organism's identity (different rappid, keys,
# logs) or are host-specific binaries (venv) that won't relocate cleanly.
KERNEL_COPY_SKIP_DIRS = {
    "__pycache__", ".git", ".idea", ".vscode",
    "venv", ".venv", "node_modules", "logs",
    "keys", "peers",
}
KERNEL_COPY_SKIP_SUFFIXES = (".pyc", ".pyo", ".log", ".swp")
KERNEL_COPY_SKIP_FILES = {
    ".DS_Store", ".copilot_token", ".copilot_session", ".copilot_pending",
    ".brainstem_book.json", "brainstem.log", "lifecycle.log",
    "rappid.json", "estate.json",
    "private-estate-map.json", "private-estate-secret",
}


def _walk_kernel_src(kernel_src: str) -> list[tuple[str, str]]:
    """Walk the kernel src tree, returning (abs_src_path, rel_dst_path) pairs.
    rel_dst_path is the path the file should land at, relative to target_home."""
    out: list[tuple[str, str]] = []
    for dirpath, dirnames, filenames in os.walk(kernel_src):
        dirnames[:] = sorted(d for d in dirnames if d not in KERNEL_COPY_SKIP_DIRS)
        rel_dir = os.path.relpath(dirpath, kernel_src)
        for fname in sorted(filenames):
            if fname in KERNEL_COPY_SKIP_FILES:
                continue
            if fname.endswith(KERNEL_COPY_SKIP_SUFFIXES):
                continue
            src_abs = os.path.join(dirpath, fname)
            if rel_dir == ".":
                rel_dst = fname
            else:
                rel_dst = os.path.join(rel_dir, fname).replace(os.sep, "/")
            out.append((src_abs, rel_dst))
    return out


def _copy_kernel_to_target(
    kernel_src: str, target_home: str, *, dry_run: bool
) -> list[dict]:
    """Carry the kernel src tree into target_home (flat layout — boot.py
    expects target_home/brainstem.py, target_home/agents/basic_agent.py).
    Returns a per-file manifest entry."""
    pairs = _walk_kernel_src(kernel_src)
    out: list[dict] = []
    for src_abs, rel_dst in pairs:
        dst_abs = os.path.join(target_home, rel_dst)
        with open(src_abs, "rb") as f:
            data = f.read()
        sha = _sha256_bytes(data)
        existed = os.path.isfile(dst_abs)
        entry = {
            "src": os.path.relpath(src_abs, kernel_src).replace(os.sep, "/"),
            "dst": rel_dst,
            "size": len(data),
            "sha256": sha,
            "existed_before": existed,
        }
        if dry_run:
            entry["action"] = "would-copy"
        else:
            os.makedirs(os.path.dirname(dst_abs) or target_home, exist_ok=True)
            with open(dst_abs, "wb") as f:
                f.write(data)
            entry["action"] = "overwrote" if existed else "copied"
        out.append(entry)
    return out


# ── Raw-URL fetcher ──────────────────────────────────────────────────────

def _raw_url(repo: str, branch: str, path: str) -> str:
    return f"{RAW_BASE}/{repo}/{branch}/{path}"


def _http_get(url: str, timeout: int = 60) -> bytes:
    """GET a URL, return body bytes. Raises urllib.error on failure."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def _network_fetcher(repo: str, branch: str) -> Callable[[str], bytes]:
    """Default fetcher: pull `<src>` from raw.githubusercontent.com."""
    def fetch(src: str) -> bytes:
        return _http_get(_raw_url(repo, branch, src))
    return fetch


# ── Manifest builder (run from a local checkout) ─────────────────────────

def _sha256_bytes(data: bytes) -> str:
    h = hashlib.sha256()
    h.update(data)
    return h.hexdigest()


def _sha256_path(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _walk_layout_for_files(src_root: str) -> list[dict]:
    """Walk LAYOUT against `src_root` and produce a flat list of
    {src, dst, size, sha256} entries — the body of MANIFEST.json."""
    entries: list[dict] = []
    for spec in LAYOUT:
        kind = spec["kind"]
        if kind == "files":
            src_dir = os.path.join(src_root, spec["src_dir"])
            if not os.path.isdir(src_dir):
                continue
            pattern = spec["pattern"]
            assert pattern.startswith("*.")
            suffix = pattern[1:]
            for name in sorted(os.listdir(src_dir)):
                if not name.endswith(suffix):
                    continue
                abs_p = os.path.join(src_dir, name)
                if not os.path.isfile(abs_p):
                    continue
                rel_src = os.path.relpath(abs_p, src_root)
                rel_dst = os.path.join(spec["dst_dir"], name)
                entries.append({
                    "src": rel_src.replace(os.sep, "/"),
                    "dst": rel_dst.replace(os.sep, "/"),
                    "size": os.path.getsize(abs_p),
                    "sha256": _sha256_path(abs_p),
                })
        elif kind == "tree":
            src_dir = os.path.join(src_root, spec["src_dir"])
            if not os.path.isdir(src_dir):
                continue
            for dirpath, _, filenames in os.walk(src_dir):
                rel_subdir = os.path.relpath(dirpath, src_dir)
                for fname in sorted(filenames):
                    abs_p = os.path.join(dirpath, fname)
                    rel_src = os.path.relpath(abs_p, src_root)
                    if rel_subdir == ".":
                        rel_dst = os.path.join(spec["dst_dir"], fname)
                    else:
                        rel_dst = os.path.join(spec["dst_dir"], rel_subdir, fname)
                    entries.append({
                        "src": rel_src.replace(os.sep, "/"),
                        "dst": rel_dst.replace(os.sep, "/"),
                        "size": os.path.getsize(abs_p),
                        "sha256": _sha256_path(abs_p),
                    })
        elif kind == "file":
            abs_p = os.path.join(src_root, spec["src_path"])
            if not os.path.isfile(abs_p):
                continue
            entries.append({
                "src": spec["src_path"],
                "dst": spec["dst_path"],
                "size": os.path.getsize(abs_p),
                "sha256": _sha256_path(abs_p),
            })
        else:  # pragma: no cover
            raise ValueError(f"unknown layout kind: {kind!r}")
    # Stable order — manifests should diff cleanly.
    entries.sort(key=lambda e: (e["dst"], e["src"]))
    return entries


def build_manifest(src_root: str, *, branch: str = DEFAULT_BRANCH) -> dict:
    """Walk a local checkout at `src_root` and return the manifest dict.
    Caller writes it to MANIFEST.json at the repo root."""
    return {
        "schema": MANIFEST_SCHEMA,
        "repo": DISTRO_REPO,
        "branch": branch,
        "files": _walk_layout_for_files(src_root),
    }


# ── Manifest validator ───────────────────────────────────────────────────

def _validate_manifest(manifest: dict) -> None:
    """Sanity-check a manifest before acting on it."""
    if not isinstance(manifest, dict):
        raise ValueError("manifest must be a JSON object")
    if manifest.get("schema") != MANIFEST_SCHEMA:
        raise ValueError(
            f"unsupported manifest schema: {manifest.get('schema')!r} "
            f"(expected {MANIFEST_SCHEMA!r})"
        )
    files = manifest.get("files")
    if not isinstance(files, list) or not files:
        raise ValueError("manifest.files must be a non-empty list")
    for i, entry in enumerate(files):
        if not isinstance(entry, dict):
            raise ValueError(f"manifest.files[{i}] is not an object")
        for k in ("src", "dst", "sha256"):
            v = entry.get(k)
            if not isinstance(v, str) or not v:
                raise ValueError(f"manifest.files[{i}].{k} is missing or not a string")
        dst = entry["dst"]
        # No absolute paths, no traversal, no sacred paths.
        if dst.startswith("/") or dst.startswith("\\") or ".." in dst.split("/"):
            raise ValueError(f"manifest.files[{i}].dst is unsafe: {dst!r}")
        if dst in SACRED_PATHS:
            raise PermissionError(
                f"manifest.files[{i}].dst targets sacred kernel file: {dst}"
            )


# ── Install application ──────────────────────────────────────────────────

def _apply_manifest(
    manifest: dict,
    home: str,
    fetcher: Callable[[str], bytes],
    *,
    dry_run: bool,
) -> list[dict]:
    """Fetch every file in the manifest via `fetcher`, verify sha256, write
    to `home`/<dst>. Returns a per-entry result list (the install manifest
    the agent surfaces back to the LLM)."""
    out: list[dict] = []
    for entry in manifest["files"]:
        src = entry["src"]
        dst_rel = entry["dst"]
        expected_sha = entry["sha256"]
        dst_abs = os.path.join(home, dst_rel)

        try:
            blob = fetcher(src)
        except urllib.error.URLError as e:
            out.append({
                "src": src, "dst": dst_rel, "action": "fetch-failed",
                "error": f"network: {e}",
            })
            continue
        except Exception as e:
            out.append({
                "src": src, "dst": dst_rel, "action": "fetch-failed",
                "error": str(e),
            })
            continue

        actual_sha = _sha256_bytes(blob)
        if actual_sha != expected_sha:
            out.append({
                "src": src, "dst": dst_rel, "action": "sha-mismatch",
                "expected_sha256": expected_sha,
                "actual_sha256": actual_sha,
            })
            continue

        size = len(blob)
        existed = os.path.isfile(dst_abs)
        if dry_run:
            out.append({
                "src": src, "dst": dst_rel, "action": "would-install",
                "size": size, "sha256": actual_sha, "existed_before": existed,
            })
            continue

        try:
            os.makedirs(os.path.dirname(dst_abs) or ".", exist_ok=True)
            with open(dst_abs, "wb") as f:
                f.write(blob)
        except OSError as e:
            out.append({
                "src": src, "dst": dst_rel, "action": "write-failed",
                "error": str(e),
            })
            continue

        out.append({
            "src": src, "dst": dst_rel,
            "action": "overwrote" if existed else "installed",
            "size": size, "sha256": actual_sha, "existed_before": existed,
        })
    return out


def _summarize(manifest_result: list[dict]) -> dict:
    """Per-action counts so the LLM can render a one-line summary."""
    summary: dict[str, int] = {}
    for r in manifest_result:
        summary[r["action"]] = summary.get(r["action"], 0) + 1
    return summary


# ── Status (what's already installed) ────────────────────────────────────

def _status_at(home: str) -> dict:
    """Report what looks like rappter-distro state currently at `home`."""
    kernel_src = _discover_kernel_src(home)
    checks = {
        "kernel_present": kernel_src is not None,
        "kernel_src": kernel_src,
        "kernel_version": _read_kernel_version(kernel_src) if kernel_src else None,
        "boot_py": os.path.isfile(os.path.join(home, "utils", "boot.py")),
        "organs_dir": os.path.isdir(os.path.join(home, "utils", "organs")),
        "senses_dir": os.path.isdir(os.path.join(home, "utils", "senses")),
        "rich_ui": False,
        "rappter_agents_dir": os.path.isdir(os.path.join(home, "agents", "@rappter")),
    }
    idx = os.path.join(home, "index.html")
    if os.path.isfile(idx):
        try:
            checks["rich_ui"] = os.path.getsize(idx) > 100_000
        except OSError:
            checks["rich_ui"] = False

    def _count(p: str, suffix: str) -> int:
        if not os.path.isdir(p):
            return 0
        return sum(1 for n in os.listdir(p) if n.endswith(suffix))

    checks["organ_count"] = _count(os.path.join(home, "utils", "organs"), "_organ.py")
    checks["sense_count"] = _count(os.path.join(home, "utils", "senses"), "_sense.py")
    checks["rappter_agent_count"] = _count(
        os.path.join(home, "agents", "@rappter"), ".py"
    )

    checks["distro_installed"] = (
        checks["boot_py"]
        and checks["organs_dir"]
        and checks["senses_dir"]
        and checks["rich_ui"]
    )
    return checks


# ── Top-level orchestration ──────────────────────────────────────────────

def install_distro(
    *,
    source_home: Optional[str] = None,
    target_home: Optional[str] = None,
    branch: str = DEFAULT_BRANCH,
    repo: str = DISTRO_REPO,
    source_dir: Optional[str] = None,
    manifest: Optional[dict] = None,
    fetcher: Optional[Callable[[str], bytes]] = None,
    dry_run: bool = False,
) -> dict:
    """Hatch the rappter distro into its own folder, side-by-side with the
    canonical grail brainstem.

    Two phases:
      1. KERNEL COPY — find the brainstem.py under `source_home`, then copy
         the entire kernel src tree into `target_home` (flat layout). The
         global grail install is never modified.
      2. DISTRO LAY — fetch MANIFEST.json + each file from
         raw.githubusercontent.com/<repo>/<branch>/ (or use a test
         override), verify sha256, lay onto `target_home`.

    After both phases the user runs `python <target_home>/utils/boot.py` to
    bring up the hatched rappter organism. The original brainstem at
    `source_home` continues to run as before — both can live in peace.

    Source resolution priority (for the distro lay phase):
      1. source_dir       — read distro bytes from a local checkout.
      2. manifest+fetcher — caller pre-supplied both.
      3. fetcher          — caller supplies fetcher; agent fetches MANIFEST.json through it.
      4. network          — default: raw.githubusercontent.com.

    Never raises. All failures are reported in the returned dict.
    """
    source_home = source_home or _default_source_home()
    target_home = target_home or _default_target_home()

    result: dict = {
        "ok": False,
        "action": "dry-run" if dry_run else "hatch",
        "source_home": source_home,
        "target_home": target_home,
        "repo": repo,
        "branch": branch,
        "source": None,
        "kernel_src": None,
        "kernel_version": None,
        "kernel_files_copied": 0,
        "distro_files_installed": 0,
        "kernel_copy_manifest": [],
        "distro_manifest": [],
        "summary": {},
        "note": "",
        "post_install": f"python {os.path.join(target_home, 'utils', 'boot.py')}",
        "error": None,
    }

    ok, msg, kernel_src = _verify_kernel_present(source_home)
    if not ok:
        result["error"] = msg
        return result
    result["kernel_src"] = kernel_src
    result["kernel_version"] = _read_kernel_version(kernel_src)

    # Phase 1: kernel copy. Skipped only when source and target collide
    # (overlay mode — kept for the rare operator who wants to re-hatch
    # over their own kernel rather than into a sibling folder).
    overlay = os.path.abspath(target_home) == os.path.abspath(kernel_src)
    if overlay:
        result["note"] = "overlay mode — target_home == kernel_src, skipping kernel copy"
    else:
        if not dry_run:
            try:
                os.makedirs(target_home, exist_ok=True)
            except OSError as e:
                result["error"] = f"could not create target_home: {e}"
                return result
        try:
            kernel_copy_result = _copy_kernel_to_target(
                kernel_src, target_home, dry_run=dry_run
            )
        except OSError as e:
            result["error"] = f"kernel copy failed: {e}"
            return result
        result["kernel_copy_manifest"] = kernel_copy_result
        result["kernel_files_copied"] = len(kernel_copy_result)

    # Phase 2: distro lay onto target_home.
    if source_dir is not None:
        result["source"] = "dir"
        try:
            manifest_built = build_manifest(source_dir, branch=branch)
        except Exception as e:
            result["error"] = f"could not build manifest from source_dir: {e}"
            return result

        def _dir_fetcher(src: str) -> bytes:
            with open(os.path.join(source_dir, src), "rb") as f:
                return f.read()

        manifest = manifest_built
        fetcher = _dir_fetcher

    else:
        if fetcher is None:
            result["source"] = "network"
            fetcher = _network_fetcher(repo, branch)
        else:
            result["source"] = "injected"

        if manifest is None:
            try:
                manifest_bytes = fetcher("MANIFEST.json")
            except urllib.error.URLError as e:
                result["error"] = f"could not fetch MANIFEST.json: {e}"
                return result
            except Exception as e:
                result["error"] = f"could not fetch MANIFEST.json: {e}"
                return result
            try:
                manifest = json.loads(manifest_bytes.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError) as e:
                result["error"] = f"MANIFEST.json is not valid JSON: {e}"
                return result

    try:
        _validate_manifest(manifest)
    except (PermissionError, ValueError) as e:
        result["error"] = str(e)
        return result

    distro_result = _apply_manifest(manifest, target_home, fetcher, dry_run=dry_run)
    result["distro_manifest"] = distro_result
    summary = _summarize(distro_result)
    result["summary"] = summary

    distro_installed = summary.get("installed", 0) + summary.get("overwrote", 0)
    distro_would = summary.get("would-install", 0)
    failed = (
        summary.get("fetch-failed", 0)
        + summary.get("sha-mismatch", 0)
        + summary.get("write-failed", 0)
    )

    result["distro_files_installed"] = (distro_would if dry_run else distro_installed)
    result["ok"] = failed == 0 and (distro_installed + distro_would) > 0

    if not result["ok"]:
        result["error"] = (
            f"{failed} distro file(s) failed; see distro_manifest for details"
            if failed else "no distro files were processed"
        )
        return result

    kernel_count = result["kernel_files_copied"]
    distro_count = result["distro_files_installed"]
    if dry_run:
        result["note"] = (
            f"dry-run: would copy {kernel_count} kernel file(s) from {kernel_src} "
            f"and lay {distro_count} distro file(s) at {target_home} "
            f"(kernel v{result['kernel_version']})"
        )
    else:
        result["note"] = (
            f"hatched {distro_count} distro file(s) over {kernel_count} kernel "
            f"file(s) at {target_home} (kernel v{result['kernel_version']}). "
            f"start the hatched organism with: {result['post_install']} "
            f"— the original brainstem at {source_home} is untouched."
        )
    return result


def check() -> dict:
    """Read-only: is a source kernel reachable, and where would the hatch land?"""
    source_home = _default_source_home()
    target_home = _default_target_home()
    ok, msg, kernel_src = _verify_kernel_present(source_home)
    return {
        "ok": ok,
        "source_home": source_home,
        "target_home": target_home,
        "kernel_src": kernel_src,
        "kernel_version": _read_kernel_version(kernel_src) if kernel_src else None,
        "note": msg,
        "manifest_url": _raw_url(DISTRO_REPO, DEFAULT_BRANCH, "MANIFEST.json"),
        "target_exists": os.path.isdir(target_home),
    }


def status() -> dict:
    """Report state at BOTH source_home (should look like grail) and
    target_home (should look like the hatched rappter organism after install)."""
    source_home = _default_source_home()
    target_home = _default_target_home()
    return {
        "source_home": source_home,
        "target_home": target_home,
        "source_checks": _status_at(source_home),
        "target_checks": _status_at(target_home),
    }


# ── Agent class ──────────────────────────────────────────────────────────

class InstallDistroAgent(BasicAgent):
    """Hot-loaded agent that installs the rappter-distro over a grail kernel
    by fetching files from raw.githubusercontent.com."""

    name = "install_rappter_distro"

    metadata = {
        "name": "install_rappter_distro",
        "description": (
            "Hatch the rappter-distro into its own folder, side-by-side with "
            "the canonical grail brainstem. Phase 1 copies the kernel src "
            "tree from source_home (default ~/.brainstem) into target_home "
            "(default ~/.brainstem-rappter). Phase 2 fetches MANIFEST.json "
            "and each distro file from raw.githubusercontent.com/kody-w/"
            "rappter-distro/<branch>/, verifies sha256, and lays them onto "
            "target_home. The original brainstem is never modified — both "
            "the bare grail kernel and the hatched rappter organism can "
            "live in peace. Always run action='check' or action='dry-run' "
            "first to preview, then action='hatch' with confirm=true."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "action": {
                    "type": "string",
                    "enum": ["check", "status", "dry-run", "hatch"],
                    "description": (
                        "'check'   = source kernel discovered? where will target land? (read-only). "
                        "'status'  = state at source_home and target_home. "
                        "'dry-run' = walk both phases, write nothing. "
                        "'hatch'   = copy kernel + lay distro. Requires confirm=true."
                    ),
                },
                "confirm": {
                    "type": "boolean",
                    "default": False,
                    "description": (
                        "Required true for action='hatch'. Without it, hatch "
                        "refuses and returns a dry-run preview instead."
                    ),
                },
                "branch": {
                    "type": "string",
                    "default": DEFAULT_BRANCH,
                    "description": (
                        f"Git branch of kody-w/rappter-distro to install from. Defaults to '{DEFAULT_BRANCH}'."
                    ),
                },
                "source_home": {
                    "type": "string",
                    "description": (
                        "Path to the canonical grail brainstem install. "
                        "Defaults to $BRAINSTEM_HOME or ~/.brainstem. "
                        "Read-only — never modified."
                    ),
                },
                "target_home": {
                    "type": "string",
                    "description": (
                        "Where to hatch the rappter organism. Defaults to "
                        "$RAPPTER_HOME or ~/.brainstem-rappter. Created if "
                        "missing; kernel + distro files land here."
                    ),
                },
            },
            "required": ["action"],
        },
    }

    def perform(
        self,
        action: str = "check",
        confirm: bool = False,
        branch: str = DEFAULT_BRANCH,
        source_home: Optional[str] = None,
        target_home: Optional[str] = None,
        **kwargs,
    ) -> str:
        if action == "check":
            return json.dumps(check())
        if action == "status":
            return json.dumps(status())
        if action == "dry-run":
            return json.dumps(install_distro(
                source_home=source_home, target_home=target_home,
                branch=branch, dry_run=True,
            ))
        # 'install' kept as a back-compat alias for 'hatch'.
        if action in ("hatch", "install"):
            if not confirm:
                preview = install_distro(
                    source_home=source_home, target_home=target_home,
                    branch=branch, dry_run=True,
                )
                return json.dumps({
                    "ok": False,
                    "error": "confirmation required",
                    "hint": "set confirm=true to proceed with the hatch",
                    "preview": preview,
                })
            return json.dumps(install_distro(
                source_home=source_home, target_home=target_home,
                branch=branch, dry_run=False,
            ))
        return json.dumps({
            "ok": False,
            "error": f"unknown action: {action!r}",
            "valid_actions": ["check", "status", "dry-run", "hatch"],
        })


# ── Standalone CLI ───────────────────────────────────────────────────────
#
# `python install_distro_agent.py --build-manifest [--src .]` — write
# MANIFEST.json against a local checkout. Used in CI / dev to refresh the
# manifest the agent ships against.
#
# `python install_distro_agent.py [--check|--status|--dry-run|--confirm]` —
# run the same flows as the agent but without the brainstem in the loop.

def _main(argv: list[str]) -> int:
    branch = DEFAULT_BRANCH
    dry_run = False
    do_check = False
    do_status = False
    do_build = False
    confirm = False
    src = "."
    out_path: Optional[str] = None
    source_home: Optional[str] = None
    target_home: Optional[str] = None
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--dry-run":
            dry_run = True
        elif a == "--check":
            do_check = True
        elif a == "--status":
            do_status = True
        elif a == "--build-manifest":
            do_build = True
        elif a == "--confirm":
            confirm = True
        elif a == "--branch" and i + 1 < len(argv):
            branch = argv[i + 1]; i += 1
        elif a == "--src" and i + 1 < len(argv):
            src = argv[i + 1]; i += 1
        elif a == "--out" and i + 1 < len(argv):
            out_path = argv[i + 1]; i += 1
        elif a == "--source-home" and i + 1 < len(argv):
            source_home = argv[i + 1]; i += 1
        elif a == "--target-home" and i + 1 < len(argv):
            target_home = argv[i + 1]; i += 1
        elif a in ("-h", "--help"):
            print(__doc__)
            return 0
        else:
            print(f"unknown arg: {a}", file=sys.stderr)
            return 2
        i += 1

    if do_build:
        manifest = build_manifest(src, branch=branch)
        text = json.dumps(manifest, indent=2) + "\n"
        if out_path:
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(text)
            print(f"wrote {out_path} ({len(manifest['files'])} files)")
        else:
            print(text)
        return 0

    if do_check:
        print(json.dumps(check(), indent=2))
        return 0
    if do_status:
        print(json.dumps(status(), indent=2))
        return 0
    if not dry_run and not confirm:
        print(
            "refusing to hatch without --confirm. "
            "(re-run with --dry-run to preview, or add --confirm to hatch.)",
            file=sys.stderr,
        )
        return 2
    out = install_distro(
        source_home=source_home, target_home=target_home,
        branch=branch, dry_run=dry_run,
    )
    print(json.dumps(out, indent=2))
    return 0 if out["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(_main(sys.argv[1:]))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
