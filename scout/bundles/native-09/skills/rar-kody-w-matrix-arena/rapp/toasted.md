---
name: "rar-kody-w-matrix-arena"
description: "Launch a multi-tab 'Matrix Arena' against the LIVE RAPP Commons world and autonomously sync-test it. It opens real headless browser tabs into one shared walkable PeerJS world: a HOST (the leader that opens the room and records) and N FOLLOWERS (replicas that join the host's room), then drives them on their own. Use this when the user wants to test the live commons, host-led sync, multiplayer presence, signed actions/feed relay, navigation, or host succession \u2014 i.e. to 'play as the leader' and prove followers mirror the host. ACTION 'scenario' (default) runs the full test: open the host (it mints a PeerJS room), open 'n_followers' followers joined to it, wait for presence to connect, DRIVE THE HOST as leader (teleport, walk, a SIGNED say() hello, enter the voxel game + place a block, enter poker), then PROBE each follower and assert it mirrors the host (a remote presence avatar is visible AND the host's signed say() appears in the follower's feed = the sync check), then a SUCCESSION test (close the host tab and verify the senior follower survives and can open its own room). It screenshots every tab to /tmp/matrix and returns a JSON report {host_room, players[], sync_ok, succession_ok, screenshots}. 'seconds' tunes how long it lets things settle/relay. ACTION 'host' opens one host tab and reports its room id + a probe. ACTION 'join' joins an existing 'room' id and reports a probe. ACTION 'drive' drives one tab with an 'action' (where/teleport/walk/face/say/enter/voxelPlace/feed/minimap/residents/fractal/...) plus optional 'text' (for say/enter/goto) or numeric 'x','y','z' (for teleport/voxelPlace). ACTION 'probe' opens a tab and reports where/presence/feed/fractal. Headless, public world URL, no PII."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/matrix_arena_agent", "rar_sha256": "1d1c4fe075943ca79f7873608a2a683448a0bd8d3c97e89b640b4d8690cee7f1", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "kody-w", "tags": ["commons", "multiplayer", "testing", "playwright", "webrtc"]}
---

MatrixArena — a multi-tab "Matrix Arena" test harness for the live RAPP Commons.

It launches multiple real (headless) browser tabs into the SAME walkable PeerJS
world — one HOST (the leader / recorder / room opener) and N FOLLOWERS (replicas
that join the host's room) — and AUTONOMOUSLY drives + sync-tests them. The point:
let a developer "play as the leader" and verify host-led sync, navigation, signed
actions, and host succession against the actual published world.

What it does (action 'scenario'): opens the host tab (it opens a PeerJS room and
prints its room id to the console), opens N follower tabs joined to that room,
waits for presence/WebRTC to connect, then drives the HOST as the leader
(teleport, walk, a signed say() hello, enter the voxel game + place a block, enter
poker), then PROBES each follower to assert it MIRRORS the host — a remote presence
avatar is visible AND the host's signed say() shows up in the follower's signed
feed (the sync check) — then runs a SUCCESSION test by closing the host tab and
checking the senior follower survives and can open its own room. It screenshots
every tab and returns a JSON report. Drop-in BasicAgent; shells out to a Playwright
harness at ~/.brainstem/matrix_tabs.py using the brainstem venv python. No PII —
public world URL, ~ home expansion only.

Actions:
  scenario  (default) run the full host + N followers sync + succession test
  host      open a single host tab and report its room id + a probe
  join      join an existing room id and report a probe
  drive     drive one tab: an action (where/teleport/walk/say/enter/voxelPlace/...) with text/x/y/z
  probe     open a tab and report where/presence/feed/fractal

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "scenario = full host + N followers sync + succession test (default); host = open one host tab + report room id; join = join an existing room id; drive = drive one tab with an action; probe = open a tab and report its state.",
      "enum": [
        "scenario",
        "host",
        "join",
        "drive",
        "probe"
      ],
      "type": "string"
    },
    "block": {
      "description": "drive: block type for voxelPlace() (e.g. 'stone'). Default 'stone'.",
      "type": "string"
    },
    "drive_action": {
      "description": "drive: the commonsAgent method to call on the tab, e.g. 'where','teleport','walk','face','goto','enter','interact','say','voxelPlace','feed','minimap','residents','fractal','timeOfDay'.",
      "type": "string"
    },
    "n_followers": {
      "description": "scenario: how many FOLLOWER tabs to join to the host's room. Default 1.",
      "type": "integer"
    },
    "name": {
      "description": "drive/probe: a label for the tab being driven/probed (e.g. 'host' or 'follower'). Cosmetic.",
      "type": "string"
    },
    "room": {
      "description": "join: the PeerJS room id (the <ID> from a host's '?host=<ID>' line) to join.",
      "type": "string"
    },
    "seconds": {
      "description": "scenario: settle/relay window in seconds (how long to let presence connect and signed events relay before asserting). Default 20.",
      "type": "integer"
    },
    "steps": {
      "description": "drive: number of steps for walk() (paired with text='forward'|'back'|'left'|'right').",
      "type": "integer"
    },
    "text": {
      "description": "drive: a string argument for the action (the message for say(); the name for enter()/goto(), e.g. 'voxel','poker'; the direction for walk(), e.g. 'forward').",
      "type": "string"
    },
    "url": {
      "description": "Optional commons URL override. Default the live Pages site.",
      "type": "string"
    },
    "x": {
      "description": "drive: x coordinate for teleport()/voxelPlace().",
      "type": "number"
    },
    "y": {
      "description": "drive: y coordinate for teleport()/voxelPlace().",
      "type": "number"
    },
    "z": {
      "description": "drive: z coordinate for teleport()/voxelPlace().",
      "type": "number"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `matrix_arena_agent.py` and embedded as the fenced Python below (sha256 1d1c4fe075943ca7…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `matrix_arena_agent.py` first:

```bash
python3 matrix_arena_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 matrix_arena_agent.py   # or on stdin
python3 matrix_arena_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/matrix_arena_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/matrix_arena_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/matrix_arena_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
MatrixArena — a multi-tab "Matrix Arena" test harness for the live RAPP Commons.

It launches multiple real (headless) browser tabs into the SAME walkable PeerJS
world — one HOST (the leader / recorder / room opener) and N FOLLOWERS (replicas
that join the host's room) — and AUTONOMOUSLY drives + sync-tests them. The point:
let a developer "play as the leader" and verify host-led sync, navigation, signed
actions, and host succession against the actual published world.

What it does (action 'scenario'): opens the host tab (it opens a PeerJS room and
prints its room id to the console), opens N follower tabs joined to that room,
waits for presence/WebRTC to connect, then drives the HOST as the leader
(teleport, walk, a signed say() hello, enter the voxel game + place a block, enter
poker), then PROBES each follower to assert it MIRRORS the host — a remote presence
avatar is visible AND the host's signed say() shows up in the follower's signed
feed (the sync check) — then runs a SUCCESSION test by closing the host tab and
checking the senior follower survives and can open its own room. It screenshots
every tab and returns a JSON report. Drop-in BasicAgent; shells out to a Playwright
harness at ~/.brainstem/matrix_tabs.py using the brainstem venv python. No PII —
public world URL, ~ home expansion only.

Actions:
  scenario  (default) run the full host + N followers sync + succession test
  host      open a single host tab and report its room id + a probe
  join      join an existing room id and report a probe
  drive     drive one tab: an action (where/teleport/walk/say/enter/voxelPlace/...) with text/x/y/z
  probe     open a tab and report where/presence/feed/fractal
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/matrix_arena_agent",
    "version": "1.0.1",
    "display_name": "Matrix Arena",
    "description": "Drives multiple headless RAPP Commons browser tabs via a local Playwright harness to sync-test host-led presence, signed actions, and succession.",
    "author": "kody-w",
    "tags": [
        "commons",
        "multiplayer",
        "testing",
        "playwright",
        "webrtc"
    ],
    "category": "devtools",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": [
        "@rapp/basic_agent"
    ]
}

import os
import json
import subprocess

try:
    from agents.basic_agent import BasicAgent  # RAR layout
except Exception:
    try:
        from basic_agent import BasicAgent
    except Exception:
        class BasicAgent:  # tiny stub so this file loads anywhere
            def __init__(self, name=None, metadata=None):
                if name is not None:
                    self.name = name
                if metadata is not None:
                    self.metadata = metadata

            def perform(self, **kwargs):
                return "Not implemented."


PY = os.path.expanduser("~/.brainstem/venv/bin/python")
HARNESS = os.path.expanduser("~/.brainstem/matrix_tabs.py")
LIVE = "https://kody-w.github.io/rapp-commons/commons.html"


def _py():
    return PY if os.path.exists(PY) else "python3"


def _run(args, timeout):
    """Run the harness, return (parsed_json_or_none, raw_stdout, stderr, code)."""
    try:
        r = subprocess.run(
            [_py(), HARNESS] + [str(a) for a in args],
            capture_output=True, text=True, timeout=timeout,
        )
    except subprocess.TimeoutExpired as e:
        return None, (e.stdout or ""), "timeout after %ss" % timeout, 124
    except Exception as e:
        return None, "", "subprocess error: %s" % e, 1
    out = r.stdout or ""
    parsed = None
    # the harness prints a single JSON document; parse it (find first '{').
    brace = out.find("{")
    if brace >= 0:
        try:
            parsed = json.loads(out[brace:])
        except Exception:
            parsed = None
    return parsed, out, (r.stderr or ""), r.returncode


class MatrixArenaAgent(BasicAgent):
    def __init__(self):
        self.name = "MatrixArena"
        self.metadata = {
            "name": self.name,
            "description": (
                "Launch a multi-tab 'Matrix Arena' against the LIVE RAPP Commons world and autonomously "
                "sync-test it. It opens real headless browser tabs into one shared walkable PeerJS world: a "
                "HOST (the leader that opens the room and records) and N FOLLOWERS (replicas that join the "
                "host's room), then drives them on their own. Use this when the user wants to test the live "
                "commons, host-led sync, multiplayer presence, signed actions/feed relay, navigation, or host "
                "succession — i.e. to 'play as the leader' and prove followers mirror the host. ACTION 'scenario' "
                "(default) runs the full test: open the host (it mints a PeerJS room), open 'n_followers' "
                "followers joined to it, wait for presence to connect, DRIVE THE HOST as leader (teleport, walk, "
                "a SIGNED say() hello, enter the voxel game + place a block, enter poker), then PROBE each follower "
                "and assert it mirrors the host (a remote presence avatar is visible AND the host's signed say() "
                "appears in the follower's feed = the sync check), then a SUCCESSION test (close the host tab and "
                "verify the senior follower survives and can open its own room). It screenshots every tab to "
                "/tmp/matrix and returns a JSON report {host_room, players[], sync_ok, succession_ok, screenshots}. "
                "'seconds' tunes how long it lets things settle/relay. ACTION 'host' opens one host tab and reports "
                "its room id + a probe. ACTION 'join' joins an existing 'room' id and reports a probe. ACTION 'drive' "
                "drives one tab with an 'action' (where/teleport/walk/face/say/enter/voxelPlace/feed/minimap/residents/"
                "fractal/...) plus optional 'text' (for say/enter/goto) or numeric 'x','y','z' (for teleport/voxelPlace). "
                "ACTION 'probe' opens a tab and reports where/presence/feed/fractal. Headless, public world URL, no PII."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["scenario", "host", "join", "drive", "probe"],
                        "description": "scenario = full host + N followers sync + succession test (default); host = open one host tab + report room id; join = join an existing room id; drive = drive one tab with an action; probe = open a tab and report its state.",
                    },
                    "n_followers": {
                        "type": "integer",
                        "description": "scenario: how many FOLLOWER tabs to join to the host's room. Default 1.",
                    },
                    "seconds": {
                        "type": "integer",
                        "description": "scenario: settle/relay window in seconds (how long to let presence connect and signed events relay before asserting). Default 20.",
                    },
                    "room": {
                        "type": "string",
                        "description": "join: the PeerJS room id (the <ID> from a host's '?host=<ID>' line) to join.",
                    },
                    "name": {
                        "type": "string",
                        "description": "drive/probe: a label for the tab being driven/probed (e.g. 'host' or 'follower'). Cosmetic.",
                    },
                    "drive_action": {
                        "type": "string",
                        "description": "drive: the commonsAgent method to call on the tab, e.g. 'where','teleport','walk','face','goto','enter','interact','say','voxelPlace','feed','minimap','residents','fractal','timeOfDay'.",
                    },
                    "text": {
                        "type": "string",
                        "description": "drive: a string argument for the action (the message for say(); the name for enter()/goto(), e.g. 'voxel','poker'; the direction for walk(), e.g. 'forward').",
                    },
                    "steps": {
                        "type": "integer",
                        "description": "drive: number of steps for walk() (paired with text='forward'|'back'|'left'|'right').",
                    },
                    "x": {"type": "number", "description": "drive: x coordinate for teleport()/voxelPlace()."},
                    "y": {"type": "number", "description": "drive: y coordinate for teleport()/voxelPlace()."},
                    "z": {"type": "number", "description": "drive: z coordinate for teleport()/voxelPlace()."},
                    "block": {"type": "string", "description": "drive: block type for voxelPlace() (e.g. 'stone'). Default 'stone'."},
                    "url": {"type": "string", "description": "Optional commons URL override. Default the live Pages site."},
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    # ---- argument assembly for `drive` ----
    def _drive_args(self, kwargs):
        act = (kwargs.get("drive_action") or "where").strip()
        args = [act]
        if act in ("teleport",):
            args += [kwargs.get("x", 0), kwargs.get("y", 0), kwargs.get("z", 0)]
        elif act in ("voxelPlace",):
            args += [kwargs.get("x", 0), kwargs.get("y", 1), kwargs.get("z", 0), kwargs.get("block", "stone")]
        elif act in ("walk",):
            args += [kwargs.get("text", "forward"), kwargs.get("steps", 2)]
        elif act in ("say", "enter", "goto", "face", "setTimeOfDay"):
            if kwargs.get("text") is not None:
                args += [kwargs.get("text")]
        return args

    def perform(self, **kwargs):
        if not os.path.exists(HARNESS):
            return json.dumps({
                "schema": "rapp-result/1.0", "agent": self.name, "status": "error",
                "error": "harness missing at %s" % HARNESS,
            }, indent=2)

        action = (kwargs.get("action") or "scenario").strip().lower()
        url = (kwargs.get("url") or LIVE).strip()

        if action == "scenario":
            n = int(kwargs.get("n_followers") or 1)
            secs = int(kwargs.get("seconds") or 20)
            # budget: nav + joins + several settle windows + per-tab work, generous.
            timeout = 120 + (n * 30) + (secs * 4)
            report, raw, err, code = _run(["scenario", n, secs, url], timeout)
            if report is None:
                return json.dumps({
                    "schema": "rapp-result/1.0", "agent": self.name, "action": "scenario",
                    "status": "error", "error": (err or raw or "no report")[:600], "exit_code": code,
                }, indent=2)
            return json.dumps({
                "schema": "rapp-result/1.0", "agent": self.name, "action": "scenario",
                "status": "success",
                "host_room": report.get("host_room"),
                "sync_ok": report.get("sync_ok"),
                "succession_ok": report.get("succession_ok"),
                "players": report.get("players", []),
                "screenshots": report.get("screenshots", []),
                "errors": report.get("errors", []),
                "exit_code": code,
                "persona_directive": (
                    "Report the Matrix Arena run as the leader: state whether followers MIRRORED the host "
                    "(sync_ok — a remote presence avatar was visible and the host's signed say() relayed into "
                    "their feed) and whether the frontier SURVIVED the host leaving (succession_ok — the senior "
                    "follower stayed alive and could open its own room). Give the host room id, the per-player "
                    "summary, and the screenshot paths under /tmp/matrix to open."
                ),
            }, indent=2)

        elif action == "host":
            res, raw, err, code = _run(["host", url], 120)
            return json.dumps({
                "schema": "rapp-result/1.0", "agent": self.name, "action": "host",
                "status": "success" if res is not None else "error",
                "result": res, "error": (None if res is not None else (err or raw)[:400]),
            }, indent=2)

        elif action == "join":
            room = (kwargs.get("room") or "").strip()
            if not room:
                return json.dumps({"schema": "rapp-result/1.0", "agent": self.name,
                                   "status": "error", "error": "join requires 'room' (a host room id)"}, indent=2)
            res, raw, err, code = _run(["join", room, url], 120)
            return json.dumps({
                "schema": "rapp-result/1.0", "agent": self.name, "action": "join",
                "status": "success" if res is not None else "error",
                "result": res, "error": (None if res is not None else (err or raw)[:400]),
            }, indent=2)

        elif action == "drive":
            name = (kwargs.get("name") or "host").strip()
            d_args = self._drive_args(kwargs)
            res, raw, err, code = _run(["drive", name] + d_args + [url], 120)
            return json.dumps({
                "schema": "rapp-result/1.0", "agent": self.name, "action": "drive",
                "status": "success" if res is not None else "error",
                "result": res, "error": (None if res is not None else (err or raw)[:400]),
            }, indent=2)

        elif action == "probe":
            name = (kwargs.get("name") or "host").strip()
            res, raw, err, code = _run(["probe", name, url], 120)
            return json.dumps({
                "schema": "rapp-result/1.0", "agent": self.name, "action": "probe",
                "status": "success" if res is not None else "error",
                "result": res, "error": (None if res is not None else (err or raw)[:400]),
            }, indent=2)

        return json.dumps({
            "schema": "rapp-result/1.0", "agent": self.name,
            "status": "error", "error": "unknown action: %s" % action,
        }, indent=2)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
