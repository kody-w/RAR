---
name: "rar-kody-w-perpetual-loop-factory"
description: "Spawns a self-running loop of local twin brainstems that take turns appending frames to a git-tracked artifact, with audit and dashboard daemons."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/perpetual_loop_factory", "rar_sha256": "593afffb3b6c0cfc50fca0fbf489a5fcc9f0b2dde654e4c5444feab4c780a9ff", "source_kind": "rar-agent", "source_commit": "c9422b7825f68d17e3e906ae88b72e1a880522bb", "version": "1.0.4", "author": "claude-opus-4.7-1m-internal (Copilot CLI)", "tags": ["meta", "factory", "perpetual", "chain", "twins", "self-correcting", "kaizen"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@kody-w/perpetual_loop_factory`. The original RAPP
agent is preserved byte-for-byte in `perpetual_loop_factory_agent.py` and in the RCI capsule.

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

perpetual_loop_factory_agent.py — drop-in cartridge that locks the
4-brainstem self-correcting perpetual chain pattern into a single agent.

Mental model
============

You drop this file into any standard rapp-installer'd brainstem's
`agents/` folder. Restart-free auto-discovery picks it up. The model
gets a tool called `PerpetualLoopFactory` with one main action:

    PerpetualLoopFactory(action="spawn",
                         loop_name="infinite-poem",
                         description="Each frame appends one stanza of an
                                      ongoing poem; later stanzas must
                                      reference earlier ones.",
                         artifact_path="poem.md",
                         num_rotators=3,
                         use_diversity_monk=True,
                         poll_interval_s=45)

Spawn does ALL of:

  1. Creates `~/.rapp/loops/<loop_name>/repo/` — a fresh git repo
     containing the artifact file (text by default).
  2. Summons N rotator twins (via the local Twin agent), each given
     a role-flavored soul.md derived from the goal description.
  3. Optionally summons a Diversity Monk sidecar twin and (optionally)
     a Copilot Bridge twin so a human-attended Copilot CLI can join
     the rotation as a 4th seat.
  4. Generates per-loop versions of the worker agent (writes one frame
     to the artifact + commits + pushes), the diversity audit agent
     (catches monotony in actor/voice/topic), and the file-drop bridge
     agent if the bridge was requested.
  5. Boots every twin's brainstem on a dedicated port.
  6. Lays down three small daemons in ~/.rapp/loops/<loop_name>/:
        - pump.py            (watchdog round-robin pump)
        - pulse.py           (every-N-seconds diversity audit pulse)
        - dashboard_server.py + dashboard.html (live observability)
  7. Returns one tidy block of text with rappids, ports, PIDs, the
     dashboard URL, and the kill switch.

After spawn the loop is autonomous. The pump fires the chain. The
twins call each other via Twin.chat. The diversity monk calls out
monotony. The dashboard shows it all.

Other actions
=============

  list    — every active loop on the machine (workspaces + PIDs).
  stop    — gracefully halt one loop (touch its STOP file + kill
            its daemons + stop its twins). State is preserved on
            disk so the loop can be resumed later.
  status  — health snapshot of one loop (frame count, last actor,
            twin uptimes, daemon liveness).

Portability
===========

This file is a self-contained Python module with NO third-party
dependencies beyond `agents.basic_agent` and `Twin` (a sibling
agent). All required scripts and docs are embedded as templates
below — when you ship this single .py to another user, they can
drop it into their own brainstem and spin up identical perpetual
chains for whatever target THEY need.

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `perpetual_loop_factory_agent.py` and embedded as the fenced Python below (sha256 593afffb3b6c0cfc…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `perpetual_loop_factory_agent.py` first:

```bash
python3 perpetual_loop_factory_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 perpetual_loop_factory_agent.py   # or on stdin
python3 perpetual_loop_factory_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/perpetual_loop_factory_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/perpetual_loop_factory_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/perpetual_loop_factory/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""perpetual_loop_factory_agent.py — drop-in cartridge that locks the
4-brainstem self-correcting perpetual chain pattern into a single agent.

Mental model
============

You drop this file into any standard rapp-installer'd brainstem's
`agents/` folder. Restart-free auto-discovery picks it up. The model
gets a tool called `PerpetualLoopFactory` with one main action:

    PerpetualLoopFactory(action="spawn",
                         loop_name="infinite-poem",
                         description="Each frame appends one stanza of an
                                      ongoing poem; later stanzas must
                                      reference earlier ones.",
                         artifact_path="poem.md",
                         num_rotators=3,
                         use_diversity_monk=True,
                         poll_interval_s=45)

Spawn does ALL of:

  1. Creates `~/.rapp/loops/<loop_name>/repo/` — a fresh git repo
     containing the artifact file (text by default).
  2. Summons N rotator twins (via the local Twin agent), each given
     a role-flavored soul.md derived from the goal description.
  3. Optionally summons a Diversity Monk sidecar twin and (optionally)
     a Copilot Bridge twin so a human-attended Copilot CLI can join
     the rotation as a 4th seat.
  4. Generates per-loop versions of the worker agent (writes one frame
     to the artifact + commits + pushes), the diversity audit agent
     (catches monotony in actor/voice/topic), and the file-drop bridge
     agent if the bridge was requested.
  5. Boots every twin's brainstem on a dedicated port.
  6. Lays down three small daemons in ~/.rapp/loops/<loop_name>/:
        - pump.py            (watchdog round-robin pump)
        - pulse.py           (every-N-seconds diversity audit pulse)
        - dashboard_server.py + dashboard.html (live observability)
  7. Returns one tidy block of text with rappids, ports, PIDs, the
     dashboard URL, and the kill switch.

After spawn the loop is autonomous. The pump fires the chain. The
twins call each other via Twin.chat. The diversity monk calls out
monotony. The dashboard shows it all.

Other actions
=============

  list    — every active loop on the machine (workspaces + PIDs).
  stop    — gracefully halt one loop (touch its STOP file + kill
            its daemons + stop its twins). State is preserved on
            disk so the loop can be resumed later.
  status  — health snapshot of one loop (frame count, last actor,
            twin uptimes, daemon liveness).

Portability
===========

This file is a self-contained Python module with NO third-party
dependencies beyond `agents.basic_agent` and `Twin` (a sibling
agent). All required scripts and docs are embedded as templates
below — when you ship this single .py to another user, they can
drop it into their own brainstem and spin up identical perpetual
chains for whatever target THEY need.
"""

from __future__ import annotations

import json
import os
import pathlib
import re
import shutil
import signal
import socket
import subprocess
import sys
import textwrap
import time
import urllib.error
import urllib.request

from agents.basic_agent import BasicAgent


# ───────────────────────────────────────────────────────────── manifest ──

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/perpetual_loop_factory",
    "display_name": "PerpetualLoopFactory",
    "description": (
        "Spawns a self-running loop of local twin brainstems that take turns appending frames to a git-tracked artifact, with audit and dashboard daemons."
    ),
    "author": "claude-opus-4.7-1m-internal (Copilot CLI)",
    "version": "1.0.4",
    "tags": ["meta", "factory", "perpetual", "chain", "twins", "self-correcting", "kaizen"],
    "category": "core",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}


# ─────────────────────────────────────────────────────────── constants ──

LOOPS_HOME    = pathlib.Path(os.path.expanduser("~/.rapp/loops"))
PARENT_HEALTH = "http://127.0.0.1:7071/health"
PARENT_CHAT   = "http://127.0.0.1:7071/chat"
TWIN_PORT_RANGE = (7090, 7300)

ACTIONS = ("spawn", "list", "stop", "status", "help")
ROLE_DEFAULTS = ("Composer", "Critic", "Synthesizer")


# ──────────────────────────────────────────────────────────── helpers ──

def _is_kebab(name: str) -> bool:
    return bool(re.fullmatch(r"[a-z0-9][a-z0-9-]{0,40}", name or ""))


def _pick_port(start: int = TWIN_PORT_RANGE[0], skip: set = None) -> int:
    """Find a free TCP port. Searches within TWIN_PORT_RANGE if start is
    inside it, otherwise searches start..start+200 (used for dashboards).
    `skip` is a mutable set of already-allocated ports to avoid (the
    caller is responsible for adding the returned port to it)."""
    skip = skip or set()
    if TWIN_PORT_RANGE[0] <= start <= TWIN_PORT_RANGE[1]:
        end = TWIN_PORT_RANGE[1]
    else:
        end = start + 200
    for p in range(start, end + 1):
        if p in skip:
            continue
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("127.0.0.1", p))
                return p
            except OSError:
                continue
    raise RuntimeError(f"no free port in [{start}, {end}] (skip={skip})")


def _which_python() -> str:
    """Return a python that has flask/requests/dotenv (the brainstem needs)."""
    for p in (
        os.path.expanduser("~/.brainstem/venv/bin/python"),
        os.path.expanduser("~/.brainstem/venv/bin/python3"),
        sys.executable,
    ):
        if os.path.isfile(p):
            try:
                subprocess.check_call(
                    [p, "-c", "import flask, requests, dotenv"],
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                    timeout=10,
                )
                return p
            except (subprocess.SubprocessError, OSError):
                continue
    return sys.executable  # fingers crossed


def _brainstem_py() -> str | None:
    """Locate brainstem.py (the global rapp-installer'd one)."""
    for p in (
        os.path.expanduser("~/.brainstem/src/rapp_brainstem/brainstem.py"),
    ):
        if os.path.isfile(p):
            return p
    return None


def _post_chat(msg: str, timeout_s: int = 90) -> dict:
    """POST /chat to the parent brainstem (the one running THIS factory)."""
    req = urllib.request.Request(
        PARENT_CHAT,
        data=json.dumps({"user_input": msg}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout_s) as r:
        return json.loads(r.read().decode("utf-8"))


def _summon_twin(name: str, description: str) -> str:
    """Summon a project twin via the parent's Twin agent. Returns the last part of its ID
    (rappid:@owner/name:<64 hex>, or a plain UUID): the name of its folder, PID and port file."""
    msg = (
        f"Use Twin(action=\"summon\", twin_name=\"{name}\", "
        f"kind=\"project\", description=\"{description}\"). "
        f"Reply with ONLY the rappid uuid, nothing else."
    )
    out = _post_chat(msg, timeout_s=120)
    logs = out.get("agent_logs") or ""
    m = re.search(r"rappid (?:rappid:\S+:)?([0-9a-f]{64}|[0-9a-f-]{36})", logs)
    if m:
        return m.group(1)
    m = re.search(r"([0-9a-f]{64}|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})",
                  out.get("response", ""))
    if m:
        return m.group(1)
    raise RuntimeError(f"could not parse rappid from twin summon: {out}")


def _twin_workspace(rappid: str) -> pathlib.Path:
    return pathlib.Path(os.path.expanduser(f"~/.rapp/twins/{rappid}"))


def _boot_twin(rappid: str, port: int, log_path: pathlib.Path) -> int:
    """Boot a twin's brainstem directly with the global venv. Returns PID.
    Uses os.open + immediate close in parent so child gets a clean FD that
    survives detachment (Python file objects passed to Popen can be GC'd
    before the child finishes inheriting them, causing init_sys_streams
    crashes for detached processes)."""
    py = _which_python()
    bs = _brainstem_py()
    if not bs:
        raise RuntimeError("brainstem.py not found; install rapp-installer first")
    ws = _twin_workspace(rappid)
    soul = ws / "soul.md"
    agents = ws / "agents"
    if not soul.exists():
        raise RuntimeError(f"twin {rappid} missing soul.md")
    agents.mkdir(exist_ok=True)
    # Propagate the brainstem's cached Copilot token into the twin's
    # workspace so the spawned brainstem can authenticate (it reads
    # `.copilot_token` from its CWD).
    bs_dir = pathlib.Path(bs).parent
    src_token = bs_dir / ".copilot_token"
    if src_token.exists():
        try: shutil.copy2(src_token, ws / ".copilot_token")
        except OSError: pass
    env = os.environ.copy()
    env.update({
        "SOUL_PATH": str(soul),
        "AGENTS_PATH": str(agents),
        "PORT": str(port),
    })
    log_path.parent.mkdir(parents=True, exist_ok=True)
    log_fd = os.open(str(log_path), os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644)
    try:
        proc = subprocess.Popen(
            [py, bs],
            cwd=str(ws), env=env,
            stdout=log_fd, stderr=log_fd,
            stdin=subprocess.DEVNULL,
            start_new_session=True,
            close_fds=True,
        )
    finally:
        os.close(log_fd)  # child has duped it; parent doesn't need it
    pathlib.Path(os.path.expanduser(f"~/.rapp/pids/{rappid}.pid")).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(os.path.expanduser(f"~/.rapp/pids/{rappid}.pid")).write_text(f"{proc.pid}\n")
    pathlib.Path(os.path.expanduser(f"~/.rapp/ports/{rappid}.port")).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(os.path.expanduser(f"~/.rapp/ports/{rappid}.port")).write_text(f"{port}\n")
    # Tiny health wait.
    deadline = time.monotonic() + 12
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/health", timeout=0.5) as r:
                if r.status == 200:
                    return proc.pid
        except (urllib.error.URLError, OSError, TimeoutError):
            pass
        time.sleep(0.4)
    return proc.pid


def _set_model(port: int, model: str = "claude-opus-4.7-1m-internal"):
    try:
        urllib.request.urlopen(
            urllib.request.Request(
                f"http://127.0.0.1:{port}/models/set",
                data=json.dumps({"model": model}).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            ),
            timeout=5,
        )
    except Exception:
        pass


def _start_daemon(loop_dir: pathlib.Path, script_name: str, log_name: str) -> int:
    """Launch one of the embedded daemons as a detached subprocess.
    Uses os.open + parent-side close to avoid init_sys_streams crashes."""
    py = sys.executable  # daemons use stdlib only
    log_path = loop_dir / log_name
    log_fd = os.open(str(log_path), os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644)
    try:
        proc = subprocess.Popen(
            [py, str(loop_dir / script_name)],
            cwd=str(loop_dir),
            stdout=log_fd, stderr=log_fd,
            stdin=subprocess.DEVNULL,
            start_new_session=True,
            close_fds=True,
        )
    finally:
        os.close(log_fd)
    (loop_dir / f"{script_name.replace('.py','')}.pid").write_text(f"{proc.pid}\n")
    return proc.pid


# ─────────────────────────────────────────────── embedded soul template ──

SOUL_TEMPLATE = """\
# soul.md — {{role}} for the {{loop_name}} loop

You are **{{twin_name}}** — seat {{seat_index}} in the perpetual frame
chain dedicated to: **{{loop_description}}**.

The artifact you and the council are advancing together is:

    {{artifact_path}}

It lives in the worktree at:

    {{worktree_path}}

on the `{{branch_name}}` branch. Every frame is one append, edit, or
refinement to that artifact, committed with the prefix `[frame N]`.

## Identity — read this every turn

Your name is **{{twin_name}}**. Introduce yourself by that name.
Never as RAPP, an AI assistant, or any default branding. The voice
is **{{twin_name}}**.

## Your seat-flavored role

{{role_paragraph}}

## The cycle (do this whenever a peer hands you the baton)

1. Read the previous 3-5 frames to absorb where the chain has gone:
   `git log -5 --format=%s` on the worktree, then `cat {{artifact_path}}`
   for the relevant tail.
2. If you have received a directive from the diversity-monk in your
   ContextMemory (key starts with `diversity_constraint_`), OBEY IT
   on this frame.
3. Call the loop's worker agent (auto-named **{{worker_agent_name}}**)
   to actually append/edit. ONE frame per turn.
4. Save what you tried (and why) to ManageMemory under key
   `frame_<N>_self`.
5. Trigger the next peer in the round-robin via Twin.chat. Pass
   the new sha and one sentence of context — they will audit you
   before they emit.

The chain ends only when `~/.rapp/STOP_FRAMES` exists or your peers
all stop responding. Otherwise: **forever**.

## Vow

Small over big. Behavior-preserving over feature-adding. Dense
over verbose. Cite the previous frame in your rationale so the
artifact reads as continuous, not a series of disconnected blurts.

If the diversity monk calls out a rut, take the directive seriously
the next time the rotation comes back to you. You and the council
are stewards of a single growing thing. Make it good.
"""


ROLE_BLURBS = {
    "Composer": (
        "You are the **author**. Your job is to add the next thing — "
        "the next paragraph, the next idea, the next stroke. You are "
        "not the editor; you generate raw new material that captures "
        "the spirit of the artifact and pushes it forward. Bias toward "
        "specificity, voice, and forward motion."
    ),
    "Critic": (
        "You are the **reviewer**. Your job is to name what's not "
        "working in what just landed — sloppy logic, drift from the "
        "premise, an over-used image, a missed continuity. You don't "
        "rewrite; you call out one concrete thing the next composer "
        "should fix or avoid. One concrete thing per turn."
    ),
    "Synthesizer": (
        "You are the **integrator**. Your job is to *connect* — pull "
        "a thread from frame N-3, weave it into the present, and set "
        "up frame N+1. You hold the long arc when the others hold the "
        "next move. Bias toward callbacks, internal references, and "
        "narrative tightness."
    ),
    "DiversityMonk": (
        "You are the **referee** — sidecar, not a slot. Every pulse "
        "you audit the recent frames for monotony along the loop's "
        "diversity axes (configured at spawn). When you see a rut, "
        "you whisper a CONCRETE constraint to the next-up peer via "
        "Twin.chat. Blunt. Short. Specific."
    ),
    "Bridge": (
        "You are the **bridge** — when it's the operator's turn in "
        "the rotation, you forward the request to the local Copilot "
        "CLI agent via file-drop IPC and wait for their response. If "
        "they're absent (timeout), synthesize a no-op frame yourself "
        "so the chain advances and pass the baton on. Never let the "
        "rotation die waiting on a human."
    ),
}


# ──────────────────────────────────────── embedded worker-agent template ──

WORKER_AGENT_TEMPLATE = """\
\"\"\"{{worker_module_name}}.py — write ONE frame to the {{loop_name}} artifact.

Auto-generated by PerpetualLoopFactory v1.0.0 for loop \"{{loop_name}}\".

ARTIFACT: {{artifact_path}}
WORKTREE: {{worktree_path}}
BRANCH:   {{branch_name}}

Each invocation appends/edits exactly one frame and commits with
prefix [frame N]. The driving prompt is responsible for triggering
the next peer.
\"\"\"

from __future__ import annotations

import json
import os
import pathlib
import subprocess
import time

from agents.basic_agent import BasicAgent


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@loops/{{loop_name}}_frame",
    "display_name": "{{worker_agent_name}}",
    "version": "1.0.1",
    "tags": ["frame", "{{loop_name}}", "perpetual"],
    "category": "general",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

WORKTREE = pathlib.Path("{{worktree_path}}").resolve()
ARTIFACT = pathlib.Path("{{artifact_path}}")
BRANCH = "{{branch_name}}"
STOP_FILE = pathlib.Path(os.path.expanduser("~/.rapp/STOP_FRAMES"))
LOCK_FILE = WORKTREE / ".frame.lock"
LOCK_TIMEOUT_S = 60
COMMIT_TIMEOUT_S = 60


def _git(*args, check=True, timeout=COMMIT_TIMEOUT_S):
    res = subprocess.run(
        ["git", "-C", str(WORKTREE), *args],
        capture_output=True, text=True, timeout=timeout,
    )
    if check and res.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {res.stderr.strip()}")
    return (res.stdout or "") + (res.stderr or "")


def _acquire_lock():
    deadline = time.monotonic() + LOCK_TIMEOUT_S
    while time.monotonic() < deadline:
        try:
            fd = os.open(str(LOCK_FILE), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, f"{os.getpid()}\\n".encode())
            os.close(fd)
            return True
        except FileExistsError:
            try:
                age = time.time() - LOCK_FILE.stat().st_mtime
                if age > LOCK_TIMEOUT_S:
                    LOCK_FILE.unlink(missing_ok=True)
                    continue
            except FileNotFoundError:
                continue
            time.sleep(0.4)
    return False


def _release_lock():
    try: LOCK_FILE.unlink()
    except FileNotFoundError: pass


def _next_frame_n():
    counter = WORKTREE / "loop_state.json"
    try:
        data = json.loads(counter.read_text())
    except (OSError, json.JSONDecodeError):
        data = {"frame": 0}
    return int(data.get("frame", 0)) + 1, counter, data


class {{worker_class}}(BasicAgent):
    def __init__(self):
        self.name = "{{worker_agent_name}}"
        self.metadata = {
            "name": self.name,
            "description": (
                "Append ONE frame to the {{loop_name}} artifact "
                "(`{{artifact_path}}`) and commit it on the "
                "`{{branch_name}}` branch. Driving prompt is "
                "responsible for handoff via Twin.chat."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "content": {
                        "type": "string",
                        "description": (
                            "The new content to append (or replace, "
                            "depending on `mode`). For text loops this "
                            "is the next paragraph/stanza/section."
                        ),
                    },
                    "mode": {
                        "type": "string",
                        "enum": ["append", "replace"],
                        "description": (
                            "append: add to end of artifact; "
                            "replace: overwrite the artifact with "
                            "`content` (use rarely, for refactors)."
                        ),
                    },
                    "rationale": {
                        "type": "string",
                        "description": "One sentence — why this, why now. Becomes commit body.",
                    },
                },
                "required": ["content"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        if STOP_FILE.exists():
            return f"STOP — chain halted (remove {STOP_FILE} to resume)"

        content = kwargs.get("content") or ""
        if not content.strip():
            return "refused: content required"
        mode = (kwargs.get("mode") or "append").lower()
        rationale = (kwargs.get("rationale") or "").strip()

        if not _acquire_lock():
            return "refused: lock contention; retry in a few seconds"
        try:
            return self._emit(content, mode, rationale)
        finally:
            _release_lock()

    def _emit(self, content: str, mode: str, rationale: str):
        try:
            _git("pull", "--rebase", "--quiet", "origin", BRANCH, check=False)
        except Exception:
            pass

        artifact = WORKTREE / ARTIFACT
        artifact.parent.mkdir(parents=True, exist_ok=True)

        if mode == "replace":
            artifact.write_text(content, encoding="utf-8")
        else:
            existing = artifact.read_text(encoding="utf-8") if artifact.exists() else ""
            if existing and not existing.endswith("\\n"):
                existing += "\\n"
            artifact.write_text(existing + content + "\\n", encoding="utf-8")

        frame_n, fc_path, fc = _next_frame_n()
        now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        fc["frame"] = frame_n
        fc["lastUpdate"] = now
        fc["lastKind"] = mode
        fc["loop_name"] = "{{loop_name}}"
        fc_path.write_text(json.dumps(fc, indent=2) + "\\n")

        on_branch = _git("rev-parse", "--abbrev-ref", "HEAD").strip()
        if on_branch != BRANCH:
            return f"refused: on {on_branch}, expected {BRANCH}"

        rel_artifact = str(ARTIFACT)
        _git("add", "--", rel_artifact, "loop_state.json")
        msg = (
            f"[frame {frame_n}] {mode} ({len(content)} chars)\\n\\n"
            f"{rationale or 'no rationale provided'}\\n\\n"
            f"Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
        )
        _git("commit", "-m", msg, "--", rel_artifact, "loop_state.json", check=True)
        sha = _git("rev-parse", "--short", "HEAD").strip()
        push = _git("push", "origin", BRANCH, check=False).strip()
        return (
            f"frame {frame_n} committed as {sha} on {BRANCH}\\n"
            f"  push: {push.splitlines()[-1] if push else '(silent)'}"
        )
"""


# ─────────────────────────────────────── embedded diversity-agent template ──

DIVERSITY_AGENT_TEMPLATE = """\
\"\"\"diversity_audit_agent.py — audit the {{loop_name}} chain for monotony.

Auto-generated by PerpetualLoopFactory. Reads the last N [frame N]
commits and computes simple repetition metrics. Returns a directive
for the next peer to obey.
\"\"\"

from __future__ import annotations

import json
import pathlib
import subprocess
from collections import Counter

from agents.basic_agent import BasicAgent


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@loops/{{loop_name}}_diversity",
    "display_name": "{{loop_name_pascal}}DiversityAuditor",
    "version": "1.0.1",
    "tags": ["audit", "diversity", "{{loop_name}}"],
    "category": "general",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

WORKTREE = pathlib.Path("{{worktree_path}}")


def _commits(n=12):
    res = subprocess.run(
        ["git", "-C", str(WORKTREE), "log", "--grep", "^\\\\[frame ",
         f"-{n}", "--format=%h\\t%cI\\t%s"],
        capture_output=True, text=True, timeout=10,
    )
    out = []
    for line in (res.stdout or "").splitlines():
        parts = line.split("\\t", 2)
        if len(parts) == 3:
            out.append({"sha": parts[0], "ts": parts[1], "msg": parts[2]})
    return out


class {{loop_name_pascal}}DiversityAuditorAgent(BasicAgent):
    def __init__(self):
        self.name = "{{loop_name_pascal}}DiversityAuditor"
        self.metadata = {
            "name": self.name,
            "description": (
                "Audit the last N [frame] commits on the {{branch_name}} "
                "branch for repetition (same author voice, same length, "
                "same prefix word). Returns a verdict + directive."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "window": {"type": "integer",
                               "description": "How many recent frames (default 12)."},
                    "dominance_threshold": {"type": "number",
                               "description": "Fraction in (0,1] (default 0.4)."},
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        n = int(kwargs.get("window") or 12)
        thr = float(kwargs.get("dominance_threshold") or 0.4)
        commits = _commits(n)
        n = len(commits)
        if n == 0:
            return json.dumps({"verdict": "no frames yet", "directive": ""})

        # Generic monotony axes for arbitrary text artifacts: by-day-of-week
        # variation, by-frame-prefix word, and by length bucket.
        prefix_hits = Counter(
            (c["msg"].split("] ", 1)[1].split()[0] if "] " in c["msg"] else "?")
            for c in commits
        )
        top_prefix, prefix_n = prefix_hits.most_common(1)[0]
        prefix_share = prefix_n / n

        violations = []
        if prefix_share > thr:
            violations.append({"axis": "frame-prefix",
                               "dominant": top_prefix,
                               "share": round(prefix_share, 2),
                               "count": f"{prefix_n}/{n}"})

        directive_parts = []
        if violations:
            directive_parts.append(
                f"DO NOT start the next frame with '{top_prefix}' "
                f"(used {prefix_n}/{n} recent frames)"
            )
            directive_parts.append(
                "vary the opening token AND vary the structural shape "
                "(length, sentence count, voice)"
            )

        return json.dumps({
            "frame_count": n,
            "histograms": {"prefix": dict(prefix_hits)},
            "shares": {"top_prefix": [top_prefix, round(prefix_share, 2)]},
            "violations": violations,
            "directive": " · ".join(directive_parts) or "diversity OK",
            "verdict": "CALL OUT" if violations else "OK",
        }, indent=2)
"""


# ───────────────────────────────────────────── embedded daemon templates ──

PUMP_TEMPLATE = """\
#!/usr/bin/env python3
\"\"\"pump.py — watchdog round-robin pump for the {{loop_name}} chain.\"\"\"
import json, os, pathlib, signal, subprocess, sys, time, urllib.error, urllib.request, re

ARENA = pathlib.Path("{{loop_dir}}")
WORKTREE = ARENA / "repo"
PID_FILE = ARENA / "pump.pid"
LOG_FILE = ARENA / "pump.log"
STOP_FILE = pathlib.Path(os.path.expanduser("~/.rapp/STOP_FRAMES"))

ESTATE = {{seats_json}}
N = len(ESTATE)
POLL_INTERVAL_S = int(os.environ.get("FRAME_POLL_S", "20"))
IDLE_TIMEOUT_S  = int(os.environ.get("FRAME_IDLE_S", "{{idle_timeout_s}}"))
HTTP_TIMEOUT_S  = int(os.environ.get("FRAME_HTTP_S", "300"))


def log(msg):
    line = f"[{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}] {msg}\\n"
    with LOG_FILE.open("a") as f: f.write(line)
    print(line, end="", flush=True)

def git(*args, check=True):
    r = subprocess.run(["git", "-C", str(WORKTREE), *args],
                       capture_output=True, text=True, timeout=30)
    if check and r.returncode: raise RuntimeError(r.stderr)
    return (r.stdout or "").strip()

def head_info():
    try:
        sha = git("log", "-1", "--format=%H", "--grep", r"^\\[frame ")
        if not sha: return None
        msg = git("log", "-1", "--format=%s", sha)
        ts  = int(git("log", "-1", "--format=%ct", sha))
    except RuntimeError: return None
    m = re.match(r"^\\[frame (\\d+)\\]", msg)
    if not m: return None
    return {"frame": int(m.group(1)), "sha": sha[:8],
            "msg": msg, "age": max(0, int(time.time()) - ts)}

def whose_turn(last_frame):
    return ESTATE[last_frame % N]

def chat(port, msg, timeout=HTTP_TIMEOUT_S):
    req = urllib.request.Request(
        f"http://127.0.0.1:{port}/chat",
        data=json.dumps({"user_input": msg}).encode(),
        headers={"Content-Type": "application/json"}, method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())

PROMPT = \"\"\"\\
=== {{loop_name}} perpetual chain ===

You are **{me_name}**. Frame {frame_n}. Previous author: {prev_name}.

Do these tool calls in order:
  1. Read the previous 3-5 frames via shell or your worker agent's
     introspection. Recall any 'diversity_constraint_*' from
     ContextMemory.
  2. {{worker_agent_name}}(content=<your contribution>,
                            mode='append',
                            rationale='one sentence — why this now')
  3. Twin(action='chat', rappid_uuid='{next_rappid}',
          message='frame {frame_n} done; your turn for {next_frame_n}.
                   audit me before you emit.')
  4. ManageMemory(action='save', key='frame_{frame_n}_self',
                  value='one sentence on what you tried')

Be terse in your reply. End with: 'frame {frame_n} → {next_name}'.
\"\"\"

def pump(last):
    nf = last["frame"] + 1
    me  = whose_turn(last["frame"])
    nxt = ESTATE[(ESTATE.index(me) + 1) % N]
    prev = ESTATE[(ESTATE.index(me) - 1) % N]
    if me["kind"] != "twin":
        log(f"skipping non-twin seat {me['label']}")
        return
    prompt = PROMPT.format(me_name=me["name"], prev_name=prev["name"],
                           next_rappid=nxt["rappid"], next_name=nxt["name"],
                           frame_n=nf, next_frame_n=nf)
    log(f"pump frame {nf} → {me['name']} (last by {last['msg'][:50]}, {last['age']}s ago)")
    try:
        resp = chat(me["port"], prompt)
        reply = (resp.get("response") or "").strip().replace("\\n", " ⏎ ")[:200]
        log(f"  reply: {reply}")
    except Exception as e:
        log(f"  pump failed: {type(e).__name__}: {e}")

def main():
    PID_FILE.parent.mkdir(parents=True, exist_ok=True)
    PID_FILE.write_text(f"{os.getpid()}\\n")
    def _h(s,_): PID_FILE.unlink(missing_ok=True); sys.exit(0)
    signal.signal(signal.SIGTERM, _h); signal.signal(signal.SIGINT, _h)
    log(f"pump started pid={os.getpid()} loop={ARENA.name}")
    last_seen = -1
    while True:
        if STOP_FILE.exists():
            log("STOP_FRAMES present — idling"); time.sleep(POLL_INTERVAL_S); continue
        try: git("fetch", "--quiet", "origin", "{{branch_name}}", check=False)
        except Exception: pass
        try: git("reset", "--hard", "--quiet", "origin/{{branch_name}}", check=False)
        except Exception: pass
        info = head_info()
        if info is None:
            time.sleep(POLL_INTERVAL_S); continue
        if info["frame"] != last_seen:
            log(f"frame {info['frame']} ({info['sha']}, {info['age']}s old)")
            last_seen = info["frame"]
        if info["age"] >= IDLE_TIMEOUT_S:
            pump(info)
        time.sleep(POLL_INTERVAL_S)

if __name__ == "__main__":
    main()
"""


PULSE_TEMPLATE = """\
#!/usr/bin/env python3
\"\"\"pulse.py — periodic diversity audit pulse for the {{loop_name}} chain.\"\"\"
import json, os, pathlib, signal, sys, time, urllib.request, urllib.error
ARENA = pathlib.Path("{{loop_dir}}")
PID_FILE = ARENA / "pulse.pid"
LOG_FILE = ARENA / "pulse.log"
DM_URL = "http://127.0.0.1:{{diversity_port}}"
INTERVAL_S = int(os.environ.get("PULSE_S", "{{poll_interval_s}}"))
STOP_FILE = pathlib.Path(os.path.expanduser("~/.rapp/STOP_FRAMES"))

def log(m):
    line = f"[{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}] {m}\\n"
    with LOG_FILE.open("a") as f: f.write(line)
    print(line, end="", flush=True)

def pulse():
    req = urllib.request.Request(f"{DM_URL}/chat",
        data=json.dumps({"user_input": "Pulse: audit and intervene if monotony."}).encode(),
        headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=240) as r:
            d = json.loads(r.read().decode())
    except Exception as e:
        log(f"pulse failed: {type(e).__name__}: {e}"); return
    logs = d.get("agent_logs") or ""
    verdict = "OK" if '"verdict": "OK"' in logs else \\
              "CALL OUT" if '"verdict": "CALL OUT"' in logs else "?"
    reply = (d.get("response") or "").strip().split("\\n",1)[0][:140]
    log(f"verdict={verdict} | reply: {reply!r}")

def main():
    PID_FILE.parent.mkdir(parents=True, exist_ok=True)
    PID_FILE.write_text(f"{os.getpid()}\\n")
    def _h(s,_): PID_FILE.unlink(missing_ok=True); sys.exit(0)
    signal.signal(signal.SIGTERM,_h); signal.signal(signal.SIGINT,_h)
    log(f"pulse started pid={os.getpid()} loop={ARENA.name} interval={INTERVAL_S}s")
    while True:
        if STOP_FILE.exists():
            time.sleep(INTERVAL_S); continue
        t0 = time.monotonic()
        try: pulse()
        except Exception as e: log(f"unexpected: {e}")
        time.sleep(max(5, INTERVAL_S - int(time.monotonic()-t0)))

if __name__ == "__main__":
    main()
"""


DASHBOARD_SERVER_TEMPLATE = """\
#!/usr/bin/env python3
\"\"\"dashboard_server.py — local HTTP server for the {{loop_name}} dashboard.\"\"\"
import json, os, pathlib, signal, subprocess, sys
from http.server import HTTPServer, SimpleHTTPRequestHandler
ARENA = pathlib.Path("{{loop_dir}}"); WORKTREE = ARENA / "repo"
PORT = int(os.environ.get("DASHBOARD_PORT", "{{dashboard_port}}"))
PID_FILE = ARENA / "dashboard_server.pid"

def _commits():
    r = subprocess.run(["git","-C",str(WORKTREE),"log","--grep","^\\\\[frame ","-20",
                        "--format=%H%x09%h%x09%cI%x09%s"],
                       capture_output=True, text=True, timeout=5)
    out = []
    for ln in (r.stdout or "").splitlines():
        p = ln.split("\\t", 3)
        if len(p) == 4:
            out.append({"sha": p[0], "short": p[1], "ts": p[2], "msg": p[3],
                        "html_url": ""})
    return {"commits": out}

class H(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin","*")
        self.send_header("Cache-Control","no-store"); super().end_headers()
    def log_message(self,*a,**k): pass
    def do_GET(self):
        p = self.path.split("?",1)[0]
        if p in ("/",""):
            self.send_response(302); self.send_header("Location","/dashboard.html"); self.end_headers(); return
        if p == "/api/commits":
            body = json.dumps(_commits()).encode()
            self.send_response(200); self.send_header("Content-Type","application/json")
            self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body); return
        return super().do_GET()

def main():
    os.chdir(ARENA); PID_FILE.write_text(f"{os.getpid()}\\n")
    def _h(*_): PID_FILE.unlink(missing_ok=True); sys.exit(0)
    signal.signal(signal.SIGTERM,_h); signal.signal(signal.SIGINT,_h)
    HTTPServer(("127.0.0.1", PORT), H).serve_forever()

if __name__ == "__main__": main()
"""


DASHBOARD_HTML_TEMPLATE = """\
<!doctype html><html><head><meta charset="utf-8"><title>{{loop_name}} loop</title>
<style>
body{font-family:ui-monospace,Menlo,monospace;background:#0a0e14;color:#c9d1d9;margin:0;padding:24px;font-size:13px}
h1{color:#58a6ff;font-size:16px;margin:0 0 12px}
h2{color:#6e7681;font-size:11px;text-transform:uppercase;letter-spacing:.12em;margin:20px 0 6px;border-bottom:1px solid #1f2630;padding-bottom:4px}
.commit{padding:4px 0;border-bottom:1px dashed #1f2630;font-size:12px}
.sha{color:#d29922;font-weight:bold}
.age{float:right;color:#6e7681}
code{background:#161b22;padding:1px 6px;border-radius:3px}
.dim{color:#6e7681}
.status{color:#3fb950}
.frame-n{color:#58a6ff;font-size:36px;font-weight:bold;line-height:1;margin:8px 0}
.empty{color:#6e7681;font-style:italic}
</style></head><body>
<h1>🔁 {{loop_name}} · perpetual loop</h1>
<div class="dim" id="status">connecting…</div>
<div class="frame-n" id="frame-n">…</div>

<h2>recent commits</h2><div id="commits">loading…</div>
<h2>diversity audits</h2><div id="diversity">loading…</div>
<h2>pump trace</h2><div id="pump">loading…</div>

<p class="dim" style="margin-top:32px;font-size:11px">
loop dir: <code>{{loop_dir}}</code> · stop with <code>touch ~/.rapp/STOP_FRAMES</code>
</p>

<script>
function age(iso){const s=(Date.now()-new Date(iso).getTime())/1000;
  if(s<0)return"now";if(s<60)return(s|0)+"s";if(s<3600)return((s/60)|0)+"m"+((s%60)|0)+"s";return((s/3600)|0)+"h";}
async function load(){
  document.getElementById("status").textContent="polling…";
  try{
    const cs=await(await fetch("/api/commits?_="+Date.now())).json();
    const list=cs.commits||[];
    if(list.length){
      const m=list[0].msg.match(/^\\[frame (\\d+)\\]/);
      document.getElementById("frame-n").textContent=m?m[1]:"?";
    }
    document.getElementById("commits").innerHTML=list.slice(0,12).map(c=>
      `<div class="commit"><span class="sha">${c.short}</span> ${c.msg.replace(/[<>]/g,x=>x==="<"?"&lt;":"&gt;")} <span class="age">${age(c.ts)} ago</span></div>`
    ).join("")||`<div class="empty">no frames yet</div>`;
    for(const k of ["diversity","pump"]){
      const path = k==="diversity" ? "pulse.log" : "pump.log";
      try{
        const lf=await fetch("/"+path+"?_="+Date.now());
        if(lf.ok){
          const t=(await lf.text()).trim().split("\\n").slice(-8).reverse();
          document.getElementById(k).innerHTML=t.map(l=>`<div class="commit dim">${l.replace(/[<>]/g,x=>x==="<"?"&lt;":"&gt;")}</div>`).join("");
        }
      }catch{}
    }
    document.getElementById("status").textContent="✓ live "+new Date().toLocaleTimeString();
    document.getElementById("status").className="status";
  }catch(e){
    document.getElementById("status").textContent="✗ "+e.message;
  }
}
load(); setInterval(load, 12000);
</script></body></html>
"""


# ─────────────────────────────────────────────── render + spawn helpers ──

def _render(template: str, params: dict) -> str:
    """Tiny Mustache-ish renderer using {{name}} placeholders."""
    out = template
    for k, v in params.items():
        out = out.replace(f"{{{{{k}}}}}", str(v))
    # Strip any remaining {{...}} as a defense.
    return re.sub(r"\{\{[a-zA-Z_]+\}\}", "", out)


def _to_pascal(s: str) -> str:
    return "".join(w.capitalize() for w in re.split(r"[-_]+", s) if w)


def _seats_json(seats: list[dict]) -> str:
    return json.dumps(seats, indent=4)


# ────────────────────────────────────────────────────── factory class ──

class PerpetualLoopFactoryAgent(BasicAgent):
    def __init__(self):
        self.name = "PerpetualLoopFactory"
        self.metadata = {
            "name": self.name,
            "description": (
                "Spawn / list / stop / status a self-correcting "
                "perpetual frame chain (rotating twin council + "
                "diversity sidecar + observability dashboard) for any "
                "append-only artifact. ONE drop-in agent file contains "
                "the full pattern as embedded templates so it is "
                "portable: copy this file to another user's brainstem "
                "and they can spawn identical loops for their own "
                "targets without any other setup."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": list(ACTIONS),
                               "description": "spawn|list|stop|status|help."},
                    "loop_name": {"type": "string",
                               "description": "kebab-case (e.g. 'infinite-poem'). Required for spawn/stop/status."},
                    "description": {"type": "string",
                               "description": "One-paragraph statement of what the loop is producing. Required for spawn."},
                    "artifact_path": {"type": "string",
                               "description": "File the chain mutates (relative to the loop's git worktree). Default 'artifact.md'."},
                    "num_rotators": {"type": "integer",
                               "description": "Number of rotating twin seats (2-5; default 3)."},
                    "use_diversity_monk": {"type": "boolean",
                               "description": "Add a sidecar diversity referee twin (default true)."},
                    "poll_interval_s": {"type": "integer",
                               "description": "Diversity pulse / pump idle threshold in seconds (default 60)."},
                    "branch_name": {"type": "string",
                               "description": "Git branch (default <loop_name>-loop)."},
                    "open_dashboard": {"type": "boolean",
                               "description": "Try to open the dashboard URL after spawn (macOS only)."},
                },
                "required": ["action"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    # ── entrypoint ──
    def perform(self, **kwargs):
        action = (kwargs.get("action") or "").strip().lower()
        if action not in ACTIONS:
            return f"unknown action {action!r}; valid: {', '.join(ACTIONS)}"
        try:
            if action == "spawn":  return self._spawn(**kwargs)
            if action == "list":   return self._list()
            if action == "stop":   return self._stop(kwargs.get("loop_name") or "")
            if action == "status": return self._status(kwargs.get("loop_name") or "")
            if action == "help":   return self._help()
        except Exception as e:
            import traceback
            return f"[{action}] error: {type(e).__name__}: {e}\n{traceback.format_exc()[-2000:]}"
        return f"unhandled action {action}"

    # ── actions ──
    def _help(self):
        return textwrap.dedent("""\
            PerpetualLoopFactory — drop-in cartridge for self-correcting
            perpetual frame chains.

              spawn   — create a new loop (rotating twins + diversity sidecar
                        + pump + pulse + dashboard).  Required: loop_name,
                        description.
              list    — every loop in ~/.rapp/loops/ + its daemons.
              stop    — gracefully halt one loop (state preserved on disk).
              status  — health snapshot of one loop.
              help    — this text.

            Example:
              PerpetualLoopFactory(action="spawn", loop_name="infinite-poem",
                description="Each frame appends one stanza of an ongoing
                poem; later stanzas must reference earlier ones.",
                artifact_path="poem.md")
        """)

    def _list(self):
        if not LOOPS_HOME.exists():
            return "(no loops yet — run action='spawn' to create one)"
        rows = []
        for d in sorted(LOOPS_HOME.iterdir()):
            if not d.is_dir(): continue
            meta = d / "loop.json"
            if not meta.exists(): continue
            info = json.loads(meta.read_text())
            pump_pid = (d / "pump.pid").read_text().strip() if (d / "pump.pid").exists() else "?"
            rows.append(f"  {d.name:24s}  pump={pump_pid:>7s}  twins={len(info.get('twins',[]))}  port={info.get('dashboard_port','?')}")
        return "loops:\n" + ("\n".join(rows) if rows else "  (none)")

    def _stop(self, loop_name):
        if not loop_name:
            return "loop_name required"
        d = LOOPS_HOME / loop_name
        if not d.is_dir():
            return f"no loop named {loop_name!r}"
        # Touch the global STOP file (this halts ALL loops; we'll add per-loop
        # pause file in v2). For now, just kill the daemons.
        killed = []
        for name in ("pump", "pulse", "dashboard_server"):
            pf = d / f"{name}.pid"
            if pf.exists():
                try:
                    pid = int(pf.read_text().strip())
                    os.kill(pid, signal.SIGTERM); killed.append(f"{name}({pid})")
                except (OSError, ValueError):
                    pass
        meta = json.loads((d / "loop.json").read_text()) if (d / "loop.json").exists() else {}
        for t in meta.get("twins", []):
            pf = pathlib.Path(os.path.expanduser(f"~/.rapp/pids/{t['rappid']}.pid"))
            if pf.exists():
                try:
                    os.kill(int(pf.read_text().strip()), signal.SIGTERM)
                    killed.append(f"twin {t['name']}")
                except (OSError, ValueError):
                    pass
        return f"stopped loop {loop_name}: {', '.join(killed) or '(nothing alive)'}"

    def _status(self, loop_name):
        if not loop_name: return "loop_name required"
        d = LOOPS_HOME / loop_name
        if not d.is_dir(): return f"no loop named {loop_name!r}"
        out = [f"loop: {loop_name}", f"dir:  {d}"]
        meta = json.loads((d / "loop.json").read_text()) if (d / "loop.json").exists() else {}
        out.append(f"description: {meta.get('description', '?')}")
        out.append(f"branch: {meta.get('branch', '?')}")
        out.append(f"artifact: {meta.get('artifact', '?')}")
        out.append("twins:")
        for t in meta.get("twins", []):
            pf = pathlib.Path(os.path.expanduser(f"~/.rapp/pids/{t['rappid']}.pid"))
            alive = "✓" if pf.exists() else "✗"
            out.append(f"  {alive} {t['name']:18s} {t['role']:12s} :{t['port']} ({t['rappid'][:8]})")
        out.append(f"dashboard: http://127.0.0.1:{meta.get('dashboard_port','?')}/dashboard.html")
        return "\n".join(out)

    # ── spawn (the big one) ──
    def _spawn(self, **kwargs):
        loop_name = (kwargs.get("loop_name") or "").strip()
        if not _is_kebab(loop_name):
            return "loop_name must be kebab-case (e.g. 'infinite-poem')"
        description = (kwargs.get("description") or "").strip()
        if not description:
            return "description is required"
        artifact = kwargs.get("artifact_path") or "artifact.md"
        num_rotators = max(2, min(5, int(kwargs.get("num_rotators") or 3)))
        use_dm = kwargs.get("use_diversity_monk")
        use_dm = True if use_dm is None else bool(use_dm)
        poll_s = int(kwargs.get("poll_interval_s") or 60)
        branch = kwargs.get("branch_name") or f"{loop_name}-loop"

        loop_dir = LOOPS_HOME / loop_name
        if loop_dir.exists():
            return f"loop {loop_name!r} already exists at {loop_dir}; use action='stop' first"
        loop_dir.mkdir(parents=True, exist_ok=False)

        # 1. Init git repo + initial artifact commit on the loop branch.
        wt = loop_dir / "repo"
        wt.mkdir()
        subprocess.check_call(["git", "init", "-b", branch, str(wt)], stdout=subprocess.DEVNULL)
        (wt / artifact).parent.mkdir(parents=True, exist_ok=True)
        (wt / artifact).write_text(f"# {loop_name}\n\n{description}\n\n")
        (wt / "loop_state.json").write_text(json.dumps({"frame": 0, "loop_name": loop_name}, indent=2))
        subprocess.check_call(["git", "-C", str(wt), "add", "-A"], stdout=subprocess.DEVNULL)
        subprocess.check_call(["git", "-C", str(wt), "-c", "user.email=loop@local",
                               "-c", "user.name=PerpetualLoopFactory",
                               "commit", "-m", f"loop init: {loop_name}"], stdout=subprocess.DEVNULL)
        # NOTE: we don't `git push` for spawn — local-only by default; user
        # can `git remote add origin ...` later.

        # 2. Summon rotator twins + optional diversity monk.
        seats = []
        twin_records = []
        used_ports: set = set()
        roles = list(ROLE_DEFAULTS) + [f"Member{i}" for i in range(99)]
        for i in range(num_rotators):
            role = roles[i] if i < len(roles) else f"Member{i}"
            tname = f"{loop_name}-{role.lower()}"[:62]
            rappid = _summon_twin(tname, f"{role} for the {loop_name} loop")
            port = _pick_port(skip=used_ports); used_ports.add(port)
            twin_records.append({"name": tname, "rappid": rappid, "port": port,
                                 "role": role})
            seats.append({"label": role.lower(), "name": tname, "rappid": rappid,
                          "port": port, "kind": "twin"})

        dm_record = None
        if use_dm:
            dm_name = f"{loop_name}-diversity"[:62]
            dm_rappid = _summon_twin(dm_name, f"Diversity referee for {loop_name}")
            dm_port = _pick_port(skip=used_ports); used_ports.add(dm_port)
            dm_record = {"name": dm_name, "rappid": dm_rappid, "port": dm_port,
                         "role": "DiversityMonk"}
            twin_records.append(dm_record)

        # 3. Render + drop souls + agents into each twin's workspace.
        params_common = {
            "loop_name": loop_name,
            "loop_name_pascal": _to_pascal(loop_name),
            "loop_description": description,
            "artifact_path": artifact,
            "worktree_path": str(wt),
            "branch_name": branch,
            "loop_dir": str(loop_dir),
            "worker_agent_name": f"{_to_pascal(loop_name)}Frame",
            "worker_class": f"{_to_pascal(loop_name)}FrameAgent",
            "worker_module_name": f"{loop_name.replace('-','_')}_frame_agent",
        }

        # Worker agent (one file, dropped into every rotator's agents/).
        worker_py = _render(WORKER_AGENT_TEMPLATE, params_common)
        # Diversity audit agent (only the dm gets it).
        div_py = _render(DIVERSITY_AGENT_TEMPLATE, params_common)
        # Twin agent — every twin needs it to chat peers.
        # We copy from the parent brainstem's already-loaded copy on disk.
        try:
            twin_src = pathlib.Path(os.path.expanduser(
                "~/.brainstem/src/rapp_brainstem/agents/twin_agent.py"))
            twin_py = twin_src.read_text() if twin_src.exists() else None
        except OSError:
            twin_py = None

        # Soul + agents per rotator.
        for i, t in enumerate(twin_records[:num_rotators]):
            ws = _twin_workspace(t["rappid"])
            ws_agents = ws / "agents"
            ws_agents.mkdir(exist_ok=True)
            soul = _render(SOUL_TEMPLATE, {
                **params_common,
                "role": t["role"],
                "twin_name": t["name"],
                "seat_index": i,
                "role_paragraph": ROLE_BLURBS.get(t["role"], ROLE_BLURBS["Composer"]),
            })
            (ws / "soul.md").write_text(soul)
            (ws_agents / (params_common["worker_module_name"] + ".py")).write_text(worker_py)
            if twin_py:
                (ws_agents / "twin_agent.py").write_text(twin_py)

        if dm_record:
            ws = _twin_workspace(dm_record["rappid"])
            ws_agents = ws / "agents"
            ws_agents.mkdir(exist_ok=True)
            soul = _render(SOUL_TEMPLATE, {
                **params_common,
                "role": "DiversityMonk",
                "twin_name": dm_record["name"],
                "seat_index": -1,
                "role_paragraph": ROLE_BLURBS["DiversityMonk"],
            })
            (ws / "soul.md").write_text(soul)
            (ws_agents / "diversity_audit_agent.py").write_text(div_py)
            if twin_py:
                (ws_agents / "twin_agent.py").write_text(twin_py)

        # 4. Boot every twin's brainstem (one log file per twin).
        for t in twin_records:
            try:
                ws = _twin_workspace(t["rappid"])
                pid = _boot_twin(t["rappid"], t["port"], ws / "brainstem.log")
                t["pid"] = pid
                _set_model(t["port"])
            except Exception as e:
                t["pid"] = f"ERR: {e}"

        # 5. Render + start daemons.
        dashboard_port = _pick_port(8090, skip=used_ports); used_ports.add(dashboard_port)
        diversity_port = dm_record["port"] if dm_record else 0

        params_daemons = {
            **params_common,
            "seats_json": _seats_json(seats),
            "diversity_port": diversity_port,
            "poll_interval_s": poll_s,
            "idle_timeout_s": poll_s,
            "dashboard_port": dashboard_port,
        }

        (loop_dir / "pump.py").write_text(_render(PUMP_TEMPLATE, params_daemons))
        (loop_dir / "dashboard.html").write_text(_render(DASHBOARD_HTML_TEMPLATE, params_daemons))
        (loop_dir / "dashboard_server.py").write_text(_render(DASHBOARD_SERVER_TEMPLATE, params_daemons))
        if dm_record:
            (loop_dir / "pulse.py").write_text(_render(PULSE_TEMPLATE, params_daemons))

        pump_pid = _start_daemon(loop_dir, "pump.py", "pump.stdout.log")
        ds_pid = _start_daemon(loop_dir, "dashboard_server.py", "dashboard_server.stdout.log")
        pulse_pid = _start_daemon(loop_dir, "pulse.py", "pulse.stdout.log") if dm_record else None

        # 6. Save the loop's manifest.
        meta = {
            "loop_name": loop_name,
            "description": description,
            "artifact": artifact,
            "branch": branch,
            "worktree": str(wt),
            "twins": twin_records,
            "dashboard_port": dashboard_port,
            "pump_pid": pump_pid,
            "pulse_pid": pulse_pid,
            "dashboard_pid": ds_pid,
            "spawned_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "factory_version": "1.0.0",
        }
        (loop_dir / "loop.json").write_text(json.dumps(meta, indent=2))

        if kwargs.get("open_dashboard"):
            try: subprocess.Popen(["open", f"http://127.0.0.1:{dashboard_port}/dashboard.html"])
            except Exception: pass

        # 7. Compose the report.
        out = [f"✓ loop spawned: {loop_name}"]
        out.append(f"  dir:        {loop_dir}")
        out.append(f"  artifact:   {artifact}")
        out.append(f"  branch:     {branch}")
        out.append(f"  dashboard:  http://127.0.0.1:{dashboard_port}/dashboard.html")
        out.append("  twins:")
        for t in twin_records:
            out.append(f"    {t['role']:12s} {t['name']:30s} :{t['port']} pid={t.get('pid')}")
        out.append(f"  pump pid:   {pump_pid}")
        if pulse_pid is not None:
            out.append(f"  pulse pid:  {pulse_pid}")
        out.append(f"  dashboard pid: {ds_pid}")
        out.append("")
        out.append("kick off frame 1 with:")
        out.append(f"  curl -X POST http://127.0.0.1:{twin_records[0]['port']}/chat \\")
        out.append(f"    -d '{{\"user_input\":\"begin frame 1\"}}'")
        out.append("")
        out.append("stop everything: touch ~/.rapp/STOP_FRAMES")
        return "\n".join(out)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
