---
name: "rar-kody-w-launch-to-public"
description: "Snapshot a local brainstem's current state and launch it as a public repo (or graft into an existing one) so any cloud AI / brainstem can fetch from raw.githubusercontent.com and resume the work autonomously. Mirrors the ultraplan handoff pattern: local\u2192global launch with a continuation manifest. The inverse of rar_loader/graft (global\u2192local). Default dry_run=True."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/launch_to_public_agent", "rar_sha256": "15f570244d281c16313f2711c180910bd839fce61609a37545358e63b7c1ea24", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.5", "author": "kody-w", "tags": ["launch", "publish", "local-to-global", "bond-technique", "operator-mediated", "platform"]}
---

launch_to_public_agent — snapshot a local brainstem and launch it as a public repo.

The **inverse direction** of the global→local pattern. So far the stack
has shipped:

    rar_loader  / graft_neighborhood   →  GLOBAL → LOCAL
       (hot-load required agents)         (overlay public onto local repo)

This agent ships the missing direction:

    Launch  →  LOCAL → GLOBAL
       (snapshot the local brainstem's evolving state, plant it as a
        public repo with a continuation manifest, hand off to any cloud
        AI / brainstem to resume autonomously via raw.githubusercontent.com)

Mirrors the **ultraplan handoff pattern**: operator runs a thing
locally, hands the state off (with continuation instructions) to a
cloud session, work continues autonomously, results come back via the
shared substrate (GitHub).

How it works:

    1. Pack the local organism via bond.py::pack_organism — same egg
       schema (brainstem-egg/2.2-organism) used everywhere else.
    2. Compute a launch FINGERPRINT (rappid + sha256 of egg + utc) —
       the content-addressed handoff identity.
    3. Build a `rapp-launch-continuation/1.0` manifest — the markdown
       any cloud AI ingests to know what to do next.
    4. Plant or graft to target_repo (the existing graft agent's bond
       technique guarantees blind-safe additive overlay).
    5. Commit data/launch.egg + LAUNCH_CONTINUATION.md + the
       fingerprint at root.
    6. Optionally enable Pages so the gate is reachable.
    7. Return a handoff envelope including:
         - public gate URL
         - raw URL of the launch egg + continuation manifest
         - resume one-liner
         - sha256 fingerprint for verification

Default `dry_run=True` (safety — never forks/pushes by default).

Schema: `rapp-launch-result/1.0`. Bond event kind: "launch".

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "_local_brainstem_dir": {
      "description": "(test-only) treat this dir as both home + src for the snapshot.",
      "type": "string"
    },
    "_local_target_dir": {
      "description": "(test-only) graft into this local dir instead of fork+clone.",
      "type": "string"
    },
    "_skip_push": {
      "description": "(test-only) build locally but skip git push.",
      "type": "boolean"
    },
    "_workspace_dir": {
      "description": "(test-only) persistent workspace for inspection.",
      "type": "string"
    },
    "brainstem_home": {
      "description": "~/.brainstem (default). Where rappid.json + bonds.json live.",
      "type": "string"
    },
    "brainstem_src": {
      "description": "rapp_brainstem src dir (default: ~/.brainstem/src/rapp_brainstem).",
      "type": "string"
    },
    "dry_run": {
      "default": true,
      "type": "boolean"
    },
    "entry_point": {
      "description": "First action the resumer should take (one sentence).",
      "type": "string"
    },
    "instructions": {
      "description": "Markdown text \u2014 the continuation instructions any cloud AI will ingest to know what to do next.",
      "type": "string"
    },
    "kernel_version": {
      "default": "0.6.0",
      "type": "string"
    },
    "kind": {
      "default": "neighborhood",
      "type": "string"
    },
    "neighborhood_name": {
      "description": "Display name for the launched neighborhood. Defaults to repo name.",
      "type": "string"
    },
    "target_repo": {
      "description": "<owner>/<repo> destination. New repo created if absent; existing repo gets bond-technique additive graft.",
      "type": "string"
    },
    "verification_steps": {
      "description": "Optional override of the default verification checklist.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "target_repo",
    "instructions"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `launch_to_public_agent.py` and embedded as the fenced Python below (sha256 15f570244d281c16…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `launch_to_public_agent.py` first:

```bash
python3 launch_to_public_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 launch_to_public_agent.py   # or on stdin
python3 launch_to_public_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/ecosystem-grail-stack/launch_to_public_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/launch_to_public_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/launch_to_public_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""launch_to_public_agent — snapshot a local brainstem and launch it as a public repo.

The **inverse direction** of the global→local pattern. So far the stack
has shipped:

    rar_loader  / graft_neighborhood   →  GLOBAL → LOCAL
       (hot-load required agents)         (overlay public onto local repo)

This agent ships the missing direction:

    Launch  →  LOCAL → GLOBAL
       (snapshot the local brainstem's evolving state, plant it as a
        public repo with a continuation manifest, hand off to any cloud
        AI / brainstem to resume autonomously via raw.githubusercontent.com)

Mirrors the **ultraplan handoff pattern**: operator runs a thing
locally, hands the state off (with continuation instructions) to a
cloud session, work continues autonomously, results come back via the
shared substrate (GitHub).

How it works:

    1. Pack the local organism via bond.py::pack_organism — same egg
       schema (brainstem-egg/2.2-organism) used everywhere else.
    2. Compute a launch FINGERPRINT (rappid + sha256 of egg + utc) —
       the content-addressed handoff identity.
    3. Build a `rapp-launch-continuation/1.0` manifest — the markdown
       any cloud AI ingests to know what to do next.
    4. Plant or graft to target_repo (the existing graft agent's bond
       technique guarantees blind-safe additive overlay).
    5. Commit data/launch.egg + LAUNCH_CONTINUATION.md + the
       fingerprint at root.
    6. Optionally enable Pages so the gate is reachable.
    7. Return a handoff envelope including:
         - public gate URL
         - raw URL of the launch egg + continuation manifest
         - resume one-liner
         - sha256 fingerprint for verification

Default `dry_run=True` (safety — never forks/pushes by default).

Schema: `rapp-launch-result/1.0`. Bond event kind: "launch".
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import uuid

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    from basic_agent import BasicAgent


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/launch_to_public_agent",
    "version": "1.0.5",
    "display_name": "Launch to Public",
    "description": "Snapshots the local brainstem via bond.py and plants it onto a public GitHub repo with a continuation manifest and launch fingerprint.",
    "author": "kody-w",
    "tags": [
        "launch",
        "publish",
        "local-to-global",
        "bond-technique",
        "operator-mediated",
        "platform"
    ],
    "category": "platform",
    "quality_tier": "verified",
    "requires_env": [],
    "dependencies": [
        "@rapp/basic_agent"
    ]
}

SPECIES_ROOT_RAPPID = (
    "rappid:@kody-w/rapp:"
    "9a8f0a4b5a710e20f4d819a0f37d2a4c9f113b5e78fb3c29e70b54fff48a38f9"
)
_AGENT_MANAGED_FILES = {"bonds.json"}


def _now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def _run(cmd: list[str], cwd: str | None = None,
         check: bool = True) -> tuple[int, str, str]:
    """Run a bounded subprocess and return (status, stdout, stderr)."""
    try:
        process = subprocess.run(
            cmd, cwd=cwd, check=False, capture_output=True,
            text=True, timeout=120,
        )
    except FileNotFoundError as exc:
        raise RuntimeError(f"binary not found: {cmd[0]}") from exc
    if check and process.returncode != 0:
        detail = (process.stderr or process.stdout or "").strip()[:500]
        raise RuntimeError(f"{cmd[0]} failed (rc={process.returncode}): {detail}")
    return process.returncode, process.stdout or "", process.stderr or ""


def _sha256_file(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as source:
        for chunk in iter(lambda: source.read(8192), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _walk_files(root: str) -> list[str]:
    files = []
    for current, directories, names in os.walk(root):
        directories[:] = [name for name in directories if name != ".git"]
        for name in names:
            full_path = os.path.join(current, name)
            files.append(os.path.relpath(full_path, root).replace(os.sep, "/"))
    return sorted(files)


def _snapshot_upstream(root: str) -> dict:
    snapshot = {}
    for relative_path in _walk_files(root):
        full_path = os.path.join(root, relative_path)
        snapshot[relative_path] = {
            "sha256": _sha256_file(full_path),
            "size": os.path.getsize(full_path),
        }
    return snapshot


def _verify_upstream_preserved(root: str, snapshot: dict) -> tuple[list, list]:
    preserved, clobbered = [], []
    for relative_path, metadata in snapshot.items():
        if relative_path in _AGENT_MANAGED_FILES:
            continue
        full_path = os.path.join(root, relative_path)
        if not os.path.exists(full_path):
            clobbered.append({"path": relative_path, "reason": "deleted"})
        elif _sha256_file(full_path) != metadata["sha256"]:
            clobbered.append({"path": relative_path, "reason": "modified"})
        else:
            preserved.append(relative_path)
    return preserved, clobbered


def _restore_clobbered(root: str, snapshot: dict, clobbered: list,
                       backup_root: str) -> int:
    del snapshot
    restored = 0
    for record in clobbered:
        relative_path = record["path"]
        backup_path = os.path.join(backup_root, relative_path)
        target_path = os.path.join(root, relative_path)
        if not os.path.exists(backup_path):
            continue
        os.makedirs(os.path.dirname(target_path), exist_ok=True)
        shutil.copy2(backup_path, target_path)
        restored += 1
    return restored


def _infer_agent_name(filename: str, path: str) -> str:
    try:
        with open(path, encoding="utf-8") as source:
            match = re.search(
                r'"name":\s*"([A-Za-z][A-Za-z0-9_-]*)"', source.read()
            )
        if match:
            return match.group(1)
    except OSError:
        pass
    stem = filename[:-3].removesuffix("_agent")
    return "".join(part.capitalize() for part in stem.split("_") if part) + "Agent"


def _build_rar_index(base: str, owner: str, repo: str, kind: str) -> dict:
    entries = []
    agents_dir = os.path.join(base, "agents")
    if os.path.isdir(agents_dir):
        for filename in sorted(os.listdir(agents_dir)):
            if not filename.endswith(".py"):
                continue
            path = os.path.join(agents_dir, filename)
            entries.append({
                "kind": "agent",
                "name": _infer_agent_name(filename, path),
                "file": f"agents/{filename}",
                "raw_url": (
                    f"https://raw.githubusercontent.com/{owner}/{repo}/main/"
                    f"agents/{filename}"
                ),
                "sha256": _sha256_file(path),
                "schema": "rapp-agent/1.0",
            })
    return {
        "schema": "rapp-rar-index/1.0",
        "name": repo,
        "rar_for": f"{owner}/{repo}",
        "version": "1.0",
        "created_at": _now_iso(),
        "kind": kind,
        "required_for_participation": entries,
        "optional_for_participation": [],
        "kernel_base_included": [],
        "verification": {"schema": "rapp-rar-manifest/1.0", "scheme": "sha256"},
    }


def _build_scaffolding(workspace: str, *, gh_user: str, repo_name: str,
                       neighborhood_name: str, display_name: str, kind: str,
                       upstream_repo: str, upstream_commit: str,
                       agent_files: dict[str, bytes] | None = None,
                       graft_path: str = "") -> dict:
    """Write minimum neighborhood scaffolding without replacing existing files."""
    written, skipped = [], []
    base = os.path.join(workspace, graft_path) if graft_path else workspace
    os.makedirs(base, exist_ok=True)

    def write_if_absent(relative_path: str, content: str | bytes) -> bool:
        target = os.path.join(base, relative_path)
        reported_path = f"{graft_path}/{relative_path}" if graft_path else relative_path
        if os.path.exists(target):
            skipped.append({"path": reported_path, "reason": "already_in_upstream"})
            return False
        os.makedirs(os.path.dirname(target) or base, exist_ok=True)
        if isinstance(content, bytes):
            with open(target, "wb") as destination:
                destination.write(content)
        else:
            with open(target, "w", encoding="utf-8") as destination:
                destination.write(content)
        written.append({"path": reported_path})
        return True

    # Canonical keyless mint (spec §6.2): Hb("rapp/1:rappid", uuid4). owner/slug
    # (@gh_user/repo_name) locate the door; kind lives in the rappid.json record,
    # never in the string. NEVER a hash of the name (the cardinal sin). owner/slug
    # are canonicalized to the §6.1 grammar so a real login like "Kody-W" or a
    # repo "My_Repo.v2" produces a valid (lowercase, hyphenated) rappid.
    _own = re.sub(r"[^a-z0-9]+", "-", (gh_user or "anon").lower()).strip("-") or "anon"
    _slug = re.sub(r"[^a-z0-9]+", "-", (repo_name or "x").lower()).strip("-") or "x"
    rappid = (
        f"rappid:@{_own}/{_slug}:"
        + hashlib.sha256(b"rapp/1:rappid\n" + uuid.uuid4().bytes).hexdigest()
    )
    grafted_onto = {
        "upstream_repo": upstream_repo,
        "upstream_url": f"https://github.com/{upstream_repo}",
        "upstream_commit": upstream_commit,
        "graft_mode": "additive_overlay",
        "graft_path": graft_path or "(root)",
        "grafted_at": _now_iso(),
        "bond_kind": "graft",
    }
    write_if_absent("rappid.json", json.dumps({
        "schema": "rapp/1",
        "rappid": rappid,
        "kind": kind,
        "name": neighborhood_name,
        "display_name": display_name,
        "github": f"https://github.com/{gh_user}/{repo_name}",
        "url": f"https://{gh_user}.github.io/{repo_name}",
        "parent_rappid": SPECIES_ROOT_RAPPID,
        "parent_repo": "https://github.com/kody-w/RAPP",
        "planted_by": gh_user,
        "planted_at": _now_iso(),
        "kernel_version": "0.6.0",
        "grafted_onto": grafted_onto,
    }, indent=2) + "\n")
    write_if_absent("neighborhood.json", json.dumps({
        "schema": "rapp-neighborhood/1.0",
        "name": neighborhood_name,
        "display_name": display_name,
        "kind": kind,
        "visibility": "public",
        "neighborhood_rappid": rappid,
        "gate_repo": f"{gh_user}/{repo_name}",
        "gate_url": f"https://{gh_user}.github.io/{repo_name}/",
        "members_path": "members.json",
        "join_via": "public_link",
        "rar_index_path": "rar/index.json",
        "grafted_onto": grafted_onto,
    }, indent=2) + "\n")
    write_if_absent("soul.md", (
        f"# {display_name} — Soul\n\n"
        f"You are **{display_name}**, a RAPP neighborhood layered additively "
        f"on {upstream_repo}. Preserve the upstream and its identity.\n"
    ))
    write_if_absent("card.json", json.dumps({
        "schema": "rapp-card/1.0",
        "title": display_name,
        "type_line": f"Neighborhood — Graft of {upstream_repo}",
        "abilities": [{"kw": "Bond", "text": "Additive overlay; upstream preserved."}],
    }, indent=2) + "\n")
    write_if_absent("members.json", json.dumps({
        "schema": "rapp-neighborhood-members/1.0",
        "neighborhood": f"{gh_user}/{repo_name}",
        "updated_at": _now_iso(),
        "members": [{"rappid": SPECIES_ROOT_RAPPID, "github": gh_user,
                     "role": "operator", "joined_at": _now_iso()}],
        "open_to_anyone": True,
    }, indent=2) + "\n")
    write_if_absent(".nojekyll", "")

    for relative_path, content in (agent_files or {}).items():
        write_if_absent(relative_path, content)

    rar_path = os.path.join(base, "rar", "index.json")
    if os.path.exists(rar_path):
        reported = f"{graft_path}/rar/index.json" if graft_path else "rar/index.json"
        skipped.append({"path": reported, "reason": "already_in_upstream"})
    else:
        write_if_absent(
            "rar/index.json",
            json.dumps(_build_rar_index(base, gh_user, repo_name, kind), indent=2) + "\n",
        )
    return {"written": written, "skipped": skipped, "rappid": rappid}


def _gh_fork_clone(upstream: str, destination: str) -> tuple[str, str]:
    status, stdout, stderr = _run(
        ["gh", "repo", "fork", upstream, "--clone=false"], check=False
    )
    if status != 0 and "already exists" not in (stdout + stderr).lower():
        raise RuntimeError(f"gh repo fork failed: {stderr or stdout}")
    _, login, _ = _run(["gh", "api", "user", "--jq", ".login"])
    fork = f"{login.strip() or 'anon'}/{upstream.split('/')[-1]}"
    _run(["git", "clone", "--depth", "1", f"https://github.com/{fork}.git", destination])
    _, head, _ = _run(["git", "-C", destination, "rev-parse", "HEAD"])
    return fork, head.strip()


_LAUNCH_RESULT_SCHEMA = "rapp-launch-result/1.0"
_LAUNCH_CONTINUATION_SCHEMA = "rapp-launch-continuation/1.0"


def _pack_organism_egg(brainstem_home: str, brainstem_src: str,
                       kernel_version: str = "0.6.0") -> bytes:
    """Use bond.py::pack_organism to snapshot the local organism state.

    Falls back to a minimal manual snapshot if bond.py isn't importable
    (e.g. test harness without the full kernel src tree).
    """
    try:
        # Try to use the canonical packer
        sys.path.insert(0, os.path.join(brainstem_src, "utils"))
        try:
            import bond as bond_mod  # type: ignore
            return bond_mod.pack_organism(brainstem_home, brainstem_src, kernel_version)
        finally:
            sys.path.remove(os.path.join(brainstem_src, "utils"))
    except (ImportError, FileNotFoundError, OSError):
        pass
    return _minimal_egg(brainstem_home, brainstem_src, kernel_version)


def _minimal_egg(brainstem_home: str, brainstem_src: str, kernel_version: str) -> bytes:
    """Stdlib-only fallback packer — captures rappid + soul + agents/ + .brainstem_data/."""
    import io, zipfile
    counts = {"agents": 0, "soul": 0, "rappid": 0, "data": 0}
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        rj = os.path.join(brainstem_home, "rappid.json")
        if os.path.exists(rj):
            with open(rj, "rb") as f:
                z.writestr("rappid.json", f.read())
            counts["rappid"] = 1
        soul = os.path.join(brainstem_src, "soul.md")
        if os.path.exists(soul):
            with open(soul, "rb") as f:
                z.writestr("soul.md", f.read())
            counts["soul"] = 1
        for sub_arc, sub_path in (("agents", "agents"), ("data", ".brainstem_data")):
            full_sub = os.path.join(brainstem_src, sub_path)
            if not os.path.isdir(full_sub):
                continue
            for r, _, files in os.walk(full_sub):
                for fname in files:
                    full = os.path.join(r, fname)
                    rel = os.path.relpath(full, full_sub).replace(os.sep, "/")
                    with open(full, "rb") as f:
                        z.writestr(f"{sub_arc}/{rel}", f.read())
                    counts[sub_arc] = counts.get(sub_arc, 0) + 1
        manifest = {
            "schema": "brainstem-egg/2.2-organism",
            "type": "organism",
            "exported_at": _now_iso(),
            "kernel_version": kernel_version,
            "counts": counts,
            "_minimal_egg": True,
        }
        z.writestr("manifest.json", json.dumps(manifest, indent=2))
    return buf.getvalue()


def _compute_fingerprint(egg_bytes: bytes, rappid: str) -> dict:
    """Content-addressed handoff identity for this launch."""
    h = hashlib.sha256(egg_bytes).hexdigest()
    return {
        "schema": "rapp-launch-fingerprint/1.0",
        "rappid": rappid,
        "egg_sha256": h,
        "egg_sha256_short": h[:16],
        "size_bytes": len(egg_bytes),
        "size_kb": round(len(egg_bytes) / 1024, 1),
        "computed_at": _now_iso(),
    }


def _build_continuation_manifest(*, rappid: str, target_repo: str,
                                 instructions: str, fingerprint: dict,
                                 entry_point: str = "Resume the work described in the instructions block.",
                                 verification_steps: list[str] | None = None) -> str:
    """Markdown manifest any cloud AI ingests to resume the work.

    Mirrors skill.md's "single file any AI can ingest" pattern but
    with state baked in (the launch egg) and a one-time-handoff
    intent (the continuation instructions).
    """
    raw_prefix = f"https://raw.githubusercontent.com/{target_repo}/main"
    verify = verification_steps or [
        f"Fetch {raw_prefix}/data/launch.egg and verify sha256 == `{fingerprint['egg_sha256']}`",
        f"Fetch {raw_prefix}/data/launch_fingerprint.json and confirm rappid matches",
        "Hatch the egg with `python3 -m utils.bond hatch <home> data/launch.egg`",
        "Confirm the local agents/ directory has the post-hatch contents",
    ]
    return f"""# Launch Continuation — {target_repo}

> *Schema: `{_LAUNCH_CONTINUATION_SCHEMA}`. Hand-off envelope from a
> local brainstem to any cloud AI (or another brainstem) that can fetch
> from raw.githubusercontent.com. Same primitive as a `/ultraplan`
> handoff — local context snapshotted, work continues autonomously.*

## Identity

- **Rappid:** `{rappid}`
- **Egg sha256:** `{fingerprint['egg_sha256']}`
- **Size:** {fingerprint['size_kb']} KB
- **Launched at:** {fingerprint['computed_at']}
- **Target repo:** [{target_repo}](https://github.com/{target_repo})

## Where to fetch the state

- Launch egg (binary, brainstem-egg/2.2-organism):
  `{raw_prefix}/data/launch.egg`
- Fingerprint (verification record):
  `{raw_prefix}/data/launch_fingerprint.json`
- This manifest:
  `{raw_prefix}/LAUNCH_CONTINUATION.md`

## Continuation instructions

{instructions}

## Entry point

{entry_point}

## Verification (any resumer should do these)

{chr(10).join(f"{i+1}. {step}" for i, step in enumerate(verify))}

## Resume one-liner (for a brainstem with utils/bond.py available)

```bash
# 1. Fetch the egg
curl -fsSL {raw_prefix}/data/launch.egg -o /tmp/launch.egg

# 2. Verify the fingerprint
echo "{fingerprint['egg_sha256']}  /tmp/launch.egg" | shasum -a 256 -c

# 3. Hatch it (preserves any local mutations per bond.py's additive semantics)
cd ~/.brainstem/src/rapp_brainstem && python3 -m utils.bond hatch ~/.brainstem /tmp/launch.egg

# 4. Resume — your local brainstem now has the launched state. Continue per the
#    "Continuation instructions" section above.
```

## Bond cycle semantics

This launch is the **local→global** half of the bond rhythm:

- **LOCAL → GLOBAL:** this manifest (launch_to_public_agent)
- **GLOBAL → LOCAL:** rar_loader_agent (hot-load required agents)
                       graft_neighborhood_agent (overlay public scaffolding)

Together they form a continuous bond loop: local mutations launch
upward into the public substrate; global state graft-pulls back down
into local; both directions additively, sha256-verified, append-only.

## Cross-references

- bond.py egg/hatch (the snapshot/restore primitive)
- skill.md (the read-only any-AI ingest contract)
- pages/vault/Decisions/2026-05-09 — Bond Rhythm (this loop's design note)
"""


class LaunchToPublicAgent(BasicAgent):
    metadata = {
        "name": "Launch",
        "description": (
            "Snapshot a local brainstem's current state and launch it as a "
            "public repo (or graft into an existing one) so any cloud AI / "
            "brainstem can fetch from raw.githubusercontent.com and resume "
            "the work autonomously. Mirrors the ultraplan handoff pattern: "
            "local→global launch with a continuation manifest. The inverse "
            "of rar_loader/graft (global→local). Default dry_run=True."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "target_repo": {"type": "string",
                                "description": "<owner>/<repo> destination. New repo created if absent; existing repo gets bond-technique additive graft."},
                "instructions": {"type": "string",
                                 "description": "Markdown text — the continuation instructions any cloud AI will ingest to know what to do next."},
                "brainstem_home": {"type": "string",
                                   "description": "~/.brainstem (default). Where rappid.json + bonds.json live."},
                "brainstem_src": {"type": "string",
                                  "description": "rapp_brainstem src dir (default: ~/.brainstem/src/rapp_brainstem)."},
                "kernel_version": {"type": "string", "default": "0.6.0"},
                "neighborhood_name": {"type": "string",
                                      "description": "Display name for the launched neighborhood. Defaults to repo name."},
                "kind": {"type": "string", "default": "neighborhood"},
                "entry_point": {"type": "string",
                                "description": "First action the resumer should take (one sentence)."},
                "verification_steps": {"type": "array", "items": {"type": "string"},
                                       "description": "Optional override of the default verification checklist."},
                "dry_run": {"type": "boolean", "default": True},
                "_local_brainstem_dir": {"type": "string",
                                         "description": "(test-only) treat this dir as both home + src for the snapshot."},
                "_local_target_dir": {"type": "string",
                                      "description": "(test-only) graft into this local dir instead of fork+clone."},
                "_workspace_dir": {"type": "string",
                                   "description": "(test-only) persistent workspace for inspection."},
                "_skip_push": {"type": "boolean",
                               "description": "(test-only) build locally but skip git push."},
            },
            "required": ["target_repo", "instructions"],
        },
    }

    def __init__(self):
        self.name = "Launch"

    def perform(self, **kwargs) -> str:
        target_repo = (kwargs.get("target_repo") or "").strip()
        if not target_repo or "/" not in target_repo:
            return json.dumps({"ok": False, "error": "target_repo must be <owner>/<repo>"})
        instructions = (kwargs.get("instructions") or "").strip()
        if not instructions:
            return json.dumps({"ok": False, "error": "instructions required (markdown text for the resumer)"})

        dry_run = kwargs.get("dry_run", True)
        skip_push = bool(kwargs.get("_skip_push"))
        local_brainstem = kwargs.get("_local_brainstem_dir")
        local_target = kwargs.get("_local_target_dir")
        kernel_version = kwargs.get("kernel_version") or "0.6.0"
        kind = (kwargs.get("kind") or "neighborhood").strip()
        gh_user, repo_name = target_repo.split("/", 1)
        neighborhood_name = (kwargs.get("neighborhood_name") or repo_name).strip()
        entry_point = (kwargs.get("entry_point") or "").strip() or "Resume the work described in the instructions block."
        verification_steps = kwargs.get("verification_steps")

        # Resolve local brainstem state
        if local_brainstem:
            brainstem_home = local_brainstem
            brainstem_src = local_brainstem
        else:
            brainstem_home = kwargs.get("brainstem_home") or os.path.expanduser("~/.brainstem")
            brainstem_src = kwargs.get("brainstem_src") or os.path.join(brainstem_home, "src", "rapp_brainstem")

        # Read local rappid
        rappid_path = os.path.join(brainstem_home, "rappid.json")
        rappid = None
        if os.path.exists(rappid_path):
            try:
                with open(rappid_path) as f:
                    rappid = (json.load(f) or {}).get("rappid")
            except (OSError, ValueError):
                pass
        if not rappid:
            rappid = SPECIES_ROOT_RAPPID
            rappid_note = "no local rappid.json — using species root for the launch envelope"
        else:
            rappid_note = "local rappid preserved"

        # Pack the launch egg
        try:
            egg_bytes = _pack_organism_egg(brainstem_home, brainstem_src, kernel_version)
        except (FileNotFoundError, OSError) as e:
            egg_bytes = b""
            return json.dumps({"ok": False, "error": f"failed to pack egg: {e}"})
        fingerprint = _compute_fingerprint(egg_bytes, rappid)

        # Build the continuation manifest
        continuation_md = _build_continuation_manifest(
            rappid=rappid, target_repo=target_repo,
            instructions=instructions, fingerprint=fingerprint,
            entry_point=entry_point, verification_steps=verification_steps,
        )

        # Workspace lifecycle
        persistent_workspace = kwargs.get("_workspace_dir")
        cleanup_temp = None
        if persistent_workspace:
            os.makedirs(persistent_workspace, exist_ok=True)
            work_root = persistent_workspace
        else:
            cleanup_temp = tempfile.mkdtemp(prefix="rapp-launch-")
            work_root = cleanup_temp
        workspace = os.path.join(work_root, "fork")
        backup = os.path.join(work_root, "pre_graft_backup")

        try:
            # Step 1: get the destination workspace ready
            if local_target:
                if not os.path.isdir(workspace):
                    shutil.copytree(local_target, workspace)
                fork_slug = target_repo
                upstream_commit = "(local-fixture)"
            elif dry_run:
                if not os.path.isdir(workspace):
                    os.makedirs(workspace, exist_ok=True)
                fork_slug = target_repo
                upstream_commit = "(dry-run; not fetched)"
            else:
                # Try to fork; if target doesn't exist, create it
                rc, _, err = _run(["gh", "api", f"repos/{target_repo}", "--silent"], check=False)
                if rc != 0:
                    # Create the public repo
                    _run(["gh", "repo", "create", target_repo, "--public",
                          "--description", f"Launched from local brainstem ({rappid[:24]}…) — {fingerprint['egg_sha256_short']}",
                          "--clone=false"])
                    upstream_commit = "(new-repo)"
                    _run(["git", "init", workspace])
                    _run(["git", "-C", workspace, "remote", "add", "origin",
                          f"https://github.com/{target_repo}.git"])
                else:
                    fork_slug, upstream_commit = _gh_fork_clone(target_repo, workspace)

            # Step 2: snapshot upstream (preserve-local property)
            pre_snapshot = _snapshot_upstream(workspace) if os.path.isdir(workspace) else {}
            if pre_snapshot:
                shutil.copytree(workspace, backup, dirs_exist_ok=True,
                                ignore=shutil.ignore_patterns(".git"))

            # Step 3: scaffold the neighborhood files (additive only)
            scaffold = _build_scaffolding(
                workspace, gh_user=gh_user, repo_name=repo_name,
                neighborhood_name=neighborhood_name,
                display_name=neighborhood_name, kind=kind,
                upstream_repo=target_repo, upstream_commit=upstream_commit,
                agent_files=None, graft_path="",
            )

            # Step 4: write the launch egg + fingerprint + continuation manifest
            data_dir = os.path.join(workspace, "data")
            os.makedirs(data_dir, exist_ok=True)

            launch_egg_path = os.path.join(data_dir, "launch.egg")
            if not os.path.exists(launch_egg_path):
                with open(launch_egg_path, "wb") as f:
                    f.write(egg_bytes)
                scaffold["written"].append({"path": "data/launch.egg"})
            else:
                scaffold["skipped"].append({"path": "data/launch.egg", "reason": "already_exists"})

            fingerprint_path = os.path.join(data_dir, "launch_fingerprint.json")
            if not os.path.exists(fingerprint_path):
                with open(fingerprint_path, "w", encoding="utf-8") as f:
                    json.dump(fingerprint, f, indent=2)
                    f.write("\n")
                scaffold["written"].append({"path": "data/launch_fingerprint.json"})

            cont_path = os.path.join(workspace, "LAUNCH_CONTINUATION.md")
            if not os.path.exists(cont_path):
                with open(cont_path, "w", encoding="utf-8") as f:
                    f.write(continuation_md)
                scaffold["written"].append({"path": "LAUNCH_CONTINUATION.md"})

            # Step 5: hatch-back verify
            preserved, clobbered = _verify_upstream_preserved(workspace, pre_snapshot) if pre_snapshot else ([], [])
            restored = 0
            if clobbered:
                restored = _restore_clobbered(workspace, pre_snapshot, clobbered, backup)

            # Step 6: bond event "launch"
            bond_event = None
            if not dry_run or local_target:
                bonds_path = os.path.join(workspace, "bonds.json")
                bonds = {"events": []}
                if os.path.exists(bonds_path):
                    try:
                        with open(bonds_path) as f:
                            bonds = json.load(f) or {"events": []}
                    except (OSError, ValueError):
                        bonds = {"events": []}
                bond_event = {
                    "at": _now_iso(),
                    "kind": "launch",
                    "from_brainstem_rappid": rappid,
                    "to_repo": target_repo,
                    "egg_sha256": fingerprint["egg_sha256"],
                    "egg_size_bytes": fingerprint["size_bytes"],
                    "files_added": len(scaffold["written"]),
                    "files_skipped_collision": len(scaffold["skipped"]),
                    "upstream_files_preserved": len(preserved),
                    "upstream_files_clobbered": len(clobbered),
                    "upstream_files_restored": restored,
                    "rappid_note": rappid_note,
                    "note": "Local brainstem snapshot launched as public repo handoff (rapp-launch-result/1.0).",
                }
                bonds["events"].append(bond_event)
                with open(bonds_path, "w", encoding="utf-8") as f:
                    json.dump(bonds, f, indent=2)
                    f.write("\n")

            # Step 7: commit + push
            git_commit_sha = None
            if not dry_run and not skip_push:
                _run(["git", "-C", workspace, "config", "user.email", "kody-w@users.noreply.github.com"], check=False)
                _run(["git", "-C", workspace, "config", "user.name", "Kody Wildfeuer"], check=False)
                _run(["git", "-C", workspace, "add", "-A"])
                rc, _, _ = _run(["git", "-C", workspace, "commit", "-m",
                                 f"🚀 launch local brainstem snapshot to {target_repo}\n\n"
                                 f"Egg sha256: {fingerprint['egg_sha256_short']}\n"
                                 f"Rappid: {rappid[:48]}\n"
                                 f"Bond technique: additive overlay; {len(scaffold['written'])} files added; "
                                 f"{len(scaffold['skipped'])} skipped (collision).\n\n"
                                 f"Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>"],
                                check=False)
                if rc == 0:
                    rc, head, _ = _run(["git", "-C", workspace, "rev-parse", "HEAD"])
                    git_commit_sha = head.strip()
                    _run(["git", "-C", workspace, "push", "-u", "origin", "HEAD:main"])

            raw_prefix = f"https://raw.githubusercontent.com/{target_repo}/main"
            return json.dumps({
                "schema": _LAUNCH_RESULT_SCHEMA,
                "ok": True,
                "dry_run": dry_run,
                "target_repo": target_repo,
                "fingerprint": fingerprint,
                "rappid": rappid,
                "rappid_note": rappid_note,
                "handoff": {
                    "gate_url": f"https://{gh_user}.github.io/{repo_name}/",
                    "raw_egg_url": f"{raw_prefix}/data/launch.egg",
                    "raw_fingerprint_url": f"{raw_prefix}/data/launch_fingerprint.json",
                    "raw_continuation_url": f"{raw_prefix}/LAUNCH_CONTINUATION.md",
                    "resume_one_liner": (
                        f"curl -fsSL {raw_prefix}/data/launch.egg -o /tmp/launch.egg && "
                        f"echo \"{fingerprint['egg_sha256']}  /tmp/launch.egg\" | shasum -a 256 -c && "
                        "cd ~/.brainstem/src/rapp_brainstem && "
                        "python3 -m utils.bond hatch ~/.brainstem /tmp/launch.egg"
                    ),
                },
                "scaffold": scaffold,
                "bond_preserve_local": {
                    "_purpose": "Same property as graft — upstream files byte-identical post-overlay.",
                    "upstream_files_preserved": len(preserved),
                    "upstream_files_clobbered": len(clobbered),
                    "upstream_files_restored": restored,
                },
                "bond_event": bond_event,
                "git_commit_sha": git_commit_sha,
                "rhythm": {
                    "_purpose": "This is the local→global half of the bond rhythm. Pair with rar_loader / graft_neighborhood for the global→local return half. Together they form a continuous loop: local mutations launch upward; global state graft-pulls back down; both additively, sha256-verified, append-only.",
                    "this_direction": "LOCAL → GLOBAL (launch_to_public_agent)",
                    "return_direction": "GLOBAL → LOCAL (rar_loader_agent + graft_neighborhood_agent)",
                    "drift_detector": "tools/ecosystem_audit.py",
                },
                "next_step": (
                    "dry_run=True — pass dry_run=False to actually create/push to the public repo. "
                    "Then any cloud AI can fetch the LAUNCH_CONTINUATION.md and resume."
                    if dry_run else
                    f"Public handoff complete. Resume from anywhere: curl -fsSL "
                    f"{raw_prefix}/LAUNCH_CONTINUATION.md  (the manifest tells the resumer what to do)."
                ),
            }, indent=2)
        finally:
            if cleanup_temp:
                shutil.rmtree(cleanup_temp, ignore_errors=True)
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
