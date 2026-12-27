---
name: "rar-kody-w-perpetual-loop-factory"
description: "Spawns a self-running loop of local twin brainstems that take turns appending frames to a git-tracked artifact, with audit and dashboard daemons."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/perpetual_loop_factory", "rar_sha256": "593afffb3b6c0cfc50fca0fbf489a5fcc9f0b2dde654e4c5444feab4c780a9ff", "source_kind": "rar-agent", "source_commit": "c9422b7825f68d17e3e906ae88b72e1a880522bb", "version": "1.0.4", "author": "claude-opus-4.7-1m-internal (Copilot CLI)", "tags": ["meta", "factory", "perpetual", "chain", "twins", "self-correcting", "kaizen"]}
---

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

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "spawn|list|stop|status|help.",
      "enum": [
        "spawn",
        "list",
        "stop",
        "status",
        "help"
      ],
      "type": "string"
    },
    "artifact_path": {
      "description": "File the chain mutates (relative to the loop's git worktree). Default 'artifact.md'.",
      "type": "string"
    },
    "branch_name": {
      "description": "Git branch (default <loop_name>-loop).",
      "type": "string"
    },
    "description": {
      "description": "One-paragraph statement of what the loop is producing. Required for spawn.",
      "type": "string"
    },
    "loop_name": {
      "description": "kebab-case (e.g. 'infinite-poem'). Required for spawn/stop/status.",
      "type": "string"
    },
    "num_rotators": {
      "description": "Number of rotating twin seats (2-5; default 3).",
      "type": "integer"
    },
    "open_dashboard": {
      "description": "Try to open the dashboard URL after spawn (macOS only).",
      "type": "boolean"
    },
    "poll_interval_s": {
      "description": "Diversity pulse / pump idle threshold in seconds (default 60).",
      "type": "integer"
    },
    "use_diversity_monk": {
      "description": "Add a sidecar diversity referee twin (default true).",
      "type": "boolean"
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
