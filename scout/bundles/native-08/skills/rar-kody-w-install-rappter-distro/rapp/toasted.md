---
name: "rar-kody-w-install-rappter-distro"
description: "Installs the full rappter-distro over a bare kernel by fetching files from raw.githubusercontent.com with per-file sha256 verification."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/install_rappter_distro_agent", "rar_sha256": "4726c64035f3349a2a3798133b590789585ee1265c304e405b06f58251defefa", "source_kind": "rar-agent", "source_commit": "83d02905abcb28884e4e244829dbb172a4f83df7", "version": "1.0.3", "author": "Kody Wildfeuer", "tags": ["installer", "distro", "rappter", "bootstrap", "organism"]}
---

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

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "'check'   = source kernel discovered? where will target land? (read-only). 'status'  = state at source_home and target_home. 'dry-run' = walk both phases, write nothing. 'hatch'   = copy kernel + lay distro. Requires confirm=true.",
      "enum": [
        "check",
        "status",
        "dry-run",
        "hatch"
      ],
      "type": "string"
    },
    "branch": {
      "default": "main",
      "description": "Git branch of kody-w/rappter-distro to install from. Defaults to 'main'.",
      "type": "string"
    },
    "confirm": {
      "default": false,
      "description": "Required true for action='hatch'. Without it, hatch refuses and returns a dry-run preview instead.",
      "type": "boolean"
    },
    "source_home": {
      "description": "Path to the canonical grail brainstem install. Defaults to $BRAINSTEM_HOME or ~/.brainstem. Read-only \u2014 never modified.",
      "type": "string"
    },
    "target_home": {
      "description": "Where to hatch the rappter organism. Defaults to $RAPPTER_HOME or ~/.brainstem-rappter. Created if missing; kernel + distro files land here.",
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
