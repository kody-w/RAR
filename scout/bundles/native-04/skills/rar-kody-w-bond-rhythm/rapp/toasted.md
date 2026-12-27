---
name: "rar-kody-w-bond-rhythm"
description: "Pulse the Bond Rhythm \u2014 the on-going local\u2194global beat for the FULL organism (global body = offspring repos, local body = ~/.brainstem/). Runs the ecosystem audit, classifies any drift as LOCAL\u2192GLOBAL push needed (suggest Launch/Graft) vs GLOBAL\u2192LOCAL pull needed (suggest RarLoader) vs informational, and SUGGESTS concrete next-step actions. Does NOT auto-execute \u2014 operator-mediated by design. Default dry_run=True. Connection-aware: gracefully degrades to local-only when network is unavailable; the next pulse catches the body up."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/bond_rhythm_agent", "rar_sha256": "7bfa5d0afca6919cedff2409abf22fdd8a715525de81426e68025429ef7cb585", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "kody-w", "tags": ["heartbeat", "drift-detection", "ecosystem", "operator-mediated", "bond-pulse", "rhythm"]}
---

bond_rhythm_agent — the Bond Pulse heartbeat.

Per the operator's framing:
    "this is like the digital organism pulsing from its global body to
    the edge parts of its body and back again in a loop to keep them
    aligned when it is possible (connection is available)"
    "you can call this the on-going Bond Pulse: Bond Rhythm — local↔global
    on a beat pulse for the FULL organism (global + local)"

ONE organism, TWO body parts (global = offspring repos, local = the
operator's brainstem at ~/.brainstem/), ONE heartbeat. Each pulse:

    1. Run the audit (tools/ecosystem_audit.py) → see what drifted
    2. Classify each drifted offspring by direction:
         LOCAL→GLOBAL push    (offspring missing what we have locally)
         GLOBAL→LOCAL pull    (offspring has newer state than local)
         INFORMATIONAL        (cosmetic; no action needed)
    3. SUGGEST a concrete next-step action (Launch / Graft / RarLoader)
       — does NOT auto-execute. Operator-mediated by design.
    4. Record kind="rhythm" event in ~/.brainstem/bonds.json
    5. Return rapp-rhythm-pulse/1.0 envelope

Connection-aware: gracefully degrades to local-only when network is
unavailable; sets degraded=True. The next pulse with connection catches
the body up.

Schema: `rapp-rhythm-pulse/1.0`. Bond event kind: `rhythm`.
Default `dry_run=True` (cosmetic — the rhythm agent never executes
anything regardless; the flag is there for API symmetry with the
actuator agents Launch/Graft/RarLoader).

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "_audit_override": {
      "description": "(test-only) inject a synthetic audit dict; skip subprocess.",
      "type": "object"
    },
    "_bonds_file": {
      "description": "(test-only) point bonds.json at a sandboxed location.",
      "type": "string"
    },
    "allow_online": {
      "default": false,
      "description": "If true, audit fetches live offspring data; else uses fixtures.",
      "type": "boolean"
    },
    "dry_run": {
      "default": true,
      "description": "Cosmetic \u2014 rhythm agent never executes regardless.",
      "type": "boolean"
    },
    "repo_filter": {
      "description": "Restrict pulse to one offspring (name or owner/repo).",
      "type": "string"
    },
    "repo_root": {
      "description": "Override path to RAPP repo root.",
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `bond_rhythm_agent.py` and embedded as the fenced Python below (sha256 7bfa5d0afca6919c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `bond_rhythm_agent.py` first:

```bash
python3 bond_rhythm_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 bond_rhythm_agent.py   # or on stdin
python3 bond_rhythm_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/ecosystem-grail-stack/bond_rhythm_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/bond_rhythm_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/bond_rhythm_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""bond_rhythm_agent — the Bond Pulse heartbeat.

Per the operator's framing:
    "this is like the digital organism pulsing from its global body to
    the edge parts of its body and back again in a loop to keep them
    aligned when it is possible (connection is available)"
    "you can call this the on-going Bond Pulse: Bond Rhythm — local↔global
    on a beat pulse for the FULL organism (global + local)"

ONE organism, TWO body parts (global = offspring repos, local = the
operator's brainstem at ~/.brainstem/), ONE heartbeat. Each pulse:

    1. Run the audit (tools/ecosystem_audit.py) → see what drifted
    2. Classify each drifted offspring by direction:
         LOCAL→GLOBAL push    (offspring missing what we have locally)
         GLOBAL→LOCAL pull    (offspring has newer state than local)
         INFORMATIONAL        (cosmetic; no action needed)
    3. SUGGEST a concrete next-step action (Launch / Graft / RarLoader)
       — does NOT auto-execute. Operator-mediated by design.
    4. Record kind="rhythm" event in ~/.brainstem/bonds.json
    5. Return rapp-rhythm-pulse/1.0 envelope

Connection-aware: gracefully degrades to local-only when network is
unavailable; sets degraded=True. The next pulse with connection catches
the body up.

Schema: `rapp-rhythm-pulse/1.0`. Bond event kind: `rhythm`.
Default `dry_run=True` (cosmetic — the rhythm agent never executes
anything regardless; the flag is there for API symmetry with the
actuator agents Launch/Graft/RarLoader).
"""

from __future__ import annotations

import calendar
import json
import os
import subprocess
import sys
import time

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    from basic_agent import BasicAgent


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/bond_rhythm_agent",
    "version": "1.0.1",
    "display_name": "Bond Pulse",
    "description": "Audits local-versus-global RAPP repo drift, classifies push/pull direction, suggests operator actions, and records rhythm bond events.",
    "author": "kody-w",
    "tags": [
        "heartbeat",
        "drift-detection",
        "ecosystem",
        "operator-mediated",
        "bond-pulse",
        "rhythm"
    ],
    "category": "platform",
    "quality_tier": "verified",
    "requires_env": [],
    "dependencies": [
        "@rapp/basic_agent"
    ]
}


_PULSE_SCHEMA = "rapp-rhythm-pulse/1.0"
_DEFAULT_BONDS_FILE = os.path.expanduser("~/.brainstem/bonds.json")
_AUDIT_SUBPROCESS_TIMEOUT_SECONDS = 30


def _now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def _walk_up_for_repo_root(start: str) -> str | None:
    """Walk up from a starting dir looking for the marker file
    `pages/metropolis/index.json` — that's the RAPP repo root."""
    cur = os.path.abspath(start)
    for _ in range(8):
        if os.path.isfile(os.path.join(cur, "pages", "metropolis", "index.json")):
            return cur
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent
    return None


def _resolve_repo_root(override: str | None) -> str | None:
    if override is not None:
        return override if os.path.isdir(override) else None
    here = os.path.dirname(os.path.abspath(__file__))
    return _walk_up_for_repo_root(here)


def _run_audit_subprocess(repo_root: str, allow_online: bool, repo_filter: str | None,
                          timeout: int = _AUDIT_SUBPROCESS_TIMEOUT_SECONDS) -> tuple[dict | None, str | None]:
    """Run `python3 tools/ecosystem_audit.py --no-write [--online] [--repo X]`.
    Returns (audit_dict, error). One of them will be None.
    """
    audit_path = os.path.join(repo_root, "tools", "ecosystem_audit.py")
    if not os.path.isfile(audit_path):
        return None, f"audit script missing at {audit_path}"
    cmd = [sys.executable, audit_path, "--no-write", "--lenient"]
    cmd += ["--online"] if allow_online else ["--offline"]
    if repo_filter:
        cmd += ["--repo", repo_filter]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, "audit_subprocess_timeout"
    except OSError as e:
        return None, f"audit_subprocess_failed:{e}"
    if not p.stdout.strip():
        return None, f"audit_subprocess_empty_stdout (rc={p.returncode}, stderr={p.stderr.strip()[:200]})"
    try:
        return json.loads(p.stdout), None
    except (ValueError, json.JSONDecodeError) as e:
        return None, f"audit_subprocess_bad_json:{e}"


def _classify_offspring(offspring: dict) -> str:
    """Map an offspring's drift entries to a direction. Mirrors the audit's
    own classifier so callers can rely on the same vocabulary."""
    if offspring.get("skipped"):
        return "SKIPPED"
    if offspring.get("ok"):
        return "ALIGNED"
    drift = offspring.get("drift") or []
    has_kernel = any(d.get("category") == "kernel_drift" for d in drift)
    if has_kernel:
        return "GLOBAL_TO_LOCAL"
    has_missing = any(d.get("category") == "missing_files" for d in drift)
    has_schema = any(d.get("category") in ("schema_drift", "rappid_drift") for d in drift)
    if has_missing or has_schema:
        return "LOCAL_TO_GLOBAL"
    return "INFORMATIONAL"


def _suggest_action_for_offspring(offspring: dict, direction: str) -> dict | None:
    name = offspring.get("name") or "?"
    kind = offspring.get("kind") or "neighborhood"
    rappid = offspring.get("rappid") or offspring.get("entry_metropolis_rappid") or ""
    if direction == "ALIGNED" or direction == "SKIPPED":
        return None
    if direction == "LOCAL_TO_GLOBAL":
        agent = "Graft" if kind in ("neighborhood", "ant-farm", "braintrust", "workspace") else "Launch"
        gate = f"<owner>/{name}"
        return {
            "direction": direction,
            "agent_to_invoke": agent,
            "offspring": name,
            "kind": kind,
            "rappid": rappid,
            "one_liner": (f"{agent}.perform(upstream_repo={gate!r}, dry_run=False)"
                          if agent == "Graft"
                          else f"{agent}.perform(target_repo={gate!r}, instructions='…', dry_run=False)"),
            "reason": f"Offspring missing/diverged on required files; push the local version up via {agent}.",
        }
    if direction == "GLOBAL_TO_LOCAL":
        gate = f"<owner>/{name}"
        return {
            "direction": direction,
            "agent_to_invoke": "RarLoader",
            "offspring": name,
            "kind": kind,
            "rappid": rappid,
            "one_liner": f"RarLoader.perform(gate_repo={gate!r}, dry_run=False)",
            "reason": "Offspring's rar kit / kernel files differ from local cache — refresh local from offspring.",
        }
    return {
        "direction": "INFORMATIONAL",
        "agent_to_invoke": None,
        "offspring": name,
        "kind": kind,
        "rappid": rappid,
        "one_liner": None,
        "reason": "Cosmetic drift only; no action required.",
    }


def _read_bonds(path: str) -> dict:
    if not os.path.exists(path):
        return {"events": []}
    try:
        with open(path) as f:
            d = json.load(f) or {}
        if not isinstance(d.get("events"), list):
            d["events"] = []
        return d
    except (OSError, ValueError):
        return {"events": []}


def _write_bonds(path: str, doc: dict) -> bool:
    try:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w") as f:
            json.dump(doc, f, indent=2)
            f.write("\n")
        return True
    except OSError:
        return False


def _last_rhythm_event(bonds_doc: dict) -> dict | None:
    for ev in reversed(bonds_doc.get("events") or []):
        if ev.get("kind") == "rhythm":
            return ev
    return None


def _seconds_since(ts_iso: str | None) -> int | None:
    if not ts_iso:
        return None
    try:
        # Timestamps are UTC ("...Z"); calendar.timegm treats struct_time as UTC.
        return int(time.time() - calendar.timegm(time.strptime(ts_iso[:19], "%Y-%m-%dT%H:%M:%S")))
    except ValueError:
        return None


class BondRhythmAgent(BasicAgent):
    metadata = {
        "name": "BondRhythm",
        "description": (
            "Pulse the Bond Rhythm — the on-going local↔global beat for "
            "the FULL organism (global body = offspring repos, local body "
            "= ~/.brainstem/). Runs the ecosystem audit, classifies any "
            "drift as LOCAL→GLOBAL push needed (suggest Launch/Graft) vs "
            "GLOBAL→LOCAL pull needed (suggest RarLoader) vs informational, "
            "and SUGGESTS concrete next-step actions. Does NOT auto-execute "
            "— operator-mediated by design. Default dry_run=True. Connection-"
            "aware: gracefully degrades to local-only when network is "
            "unavailable; the next pulse catches the body up."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "repo_root":     {"type": "string",
                                  "description": "Override path to RAPP repo root."},
                "repo_filter":   {"type": "string",
                                  "description": "Restrict pulse to one offspring (name or owner/repo)."},
                "allow_online":  {"type": "boolean", "default": False,
                                  "description": "If true, audit fetches live offspring data; else uses fixtures."},
                "dry_run":       {"type": "boolean", "default": True,
                                  "description": "Cosmetic — rhythm agent never executes regardless."},
                "_audit_override": {"type": "object",
                                    "description": "(test-only) inject a synthetic audit dict; skip subprocess."},
                "_bonds_file":     {"type": "string",
                                    "description": "(test-only) point bonds.json at a sandboxed location."},
            },
            "required": [],
        },
    }

    def __init__(self):
        self.name = "BondRhythm"

    def perform(self, **kwargs) -> str:
        dry_run = kwargs.get("dry_run", True)
        repo_filter = kwargs.get("repo_filter")
        allow_online = bool(kwargs.get("allow_online"))
        bonds_file = kwargs.get("_bonds_file") or _DEFAULT_BONDS_FILE
        repo_root = _resolve_repo_root(kwargs.get("repo_root"))

        # Audit step (subprocess OR injected override for tests)
        audit = kwargs.get("_audit_override")
        degraded = False
        degradation_reason = None
        audit_mode = "online" if allow_online else "offline"

        if audit is None:
            if not repo_root:
                degraded = True
                degradation_reason = "repo_root_unresolved"
                audit = {"schema": "rapp-ecosystem-audit/1.0", "mode": audit_mode,
                         "offspring_count": 0, "drift_count": 0, "offspring": [],
                         "by_kind": {}, "summary": {}, "next_actions": []}
            else:
                audit, err = _run_audit_subprocess(repo_root, allow_online, repo_filter)
                if audit is None:
                    degraded = True
                    degradation_reason = err or "audit_subprocess_failed"
                    audit = {"schema": "rapp-ecosystem-audit/1.0", "mode": audit_mode,
                             "offspring_count": 0, "drift_count": 0, "offspring": [],
                             "by_kind": {}, "summary": {}, "next_actions": []}
        else:
            audit_mode = audit.get("mode") or audit_mode

        # Classify each offspring + build suggested actions
        suggested_actions: list = []
        by_direction = {"LOCAL_TO_GLOBAL": 0, "GLOBAL_TO_LOCAL": 0,
                        "INFORMATIONAL": 0, "ALIGNED": 0, "SKIPPED": 0}
        for off in (audit.get("offspring") or []):
            direction = _classify_offspring(off)
            by_direction[direction] = by_direction.get(direction, 0) + 1
            action = _suggest_action_for_offspring(off, direction)
            if action and direction != "ALIGNED" and direction != "SKIPPED":
                suggested_actions.append(action)

        # Read prior bond log; compute time-since-last-pulse
        bonds_doc = _read_bonds(bonds_file)
        prior = _last_rhythm_event(bonds_doc)
        last_pulse_at = prior.get("at") if prior else None
        time_since = _seconds_since(last_pulse_at)

        # Record this pulse as a kind="rhythm" event
        pulse_at = _now_iso()
        bond_event = {
            "at":                 pulse_at,
            "kind":               "rhythm",
            "drift_count":        audit.get("drift_count", 0),
            "offspring_audited":  audit.get("offspring_count", 0),
            "mode":               audit_mode,
            "degraded":           degraded,
            "suggested_action_count": len(suggested_actions),
            "note":               "Bond Pulse pulse — audit + classify + suggest. Operator-mediated; does not auto-execute.",
        }
        bonds_doc["events"].append(bond_event)
        _write_bonds(bonds_file, bonds_doc)

        # Build pulse envelope
        return json.dumps({
            "schema":       _PULSE_SCHEMA,
            "ok":           True,
            "dry_run":      True,  # always — operator-mediated by design
            "pulse_at":     pulse_at,
            "last_pulse_at": last_pulse_at,
            "time_since_last_pulse_seconds": time_since,
            "audit_mode":   audit_mode,
            "degraded":     degraded,
            "degradation_reason": degradation_reason,
            "drift_count":  audit.get("drift_count", 0),
            "offspring_count": audit.get("offspring_count", 0),
            "suggested_actions": suggested_actions,
            "by_direction": by_direction,
            "rhythm": {
                "_purpose": (
                    "This is the local↔global Bond Pulse heartbeat for the FULL organism "
                    "(global = offspring repos; local = ~/.brainstem/). The pulse SUGGESTS "
                    "directional actions; it never auto-executes. Operator drives Launch / "
                    "Graft / RarLoader explicitly. When degraded=True the pulse falls back "
                    "to local-only inspection; when connection returns, the next pulse "
                    "catches the body up — no data loss, no clobbering."
                ),
                "global_body":   "the GitHub-substrate offspring repos",
                "local_body":    "the brainstem at ~/.brainstem/",
                "actuators":     ["Launch (LOCAL→GLOBAL)", "Graft (LOCAL→GLOBAL)", "RarLoader (GLOBAL→LOCAL)"],
                "drift_detector": "tools/ecosystem_audit.py",
                "operator_mediated": True,
            },
            "bond_event":   bond_event,
            "audit_summary": audit.get("summary"),
            "next_step": (
                "drift_count=0 — full organism aligned. No action needed; next pulse will re-verify."
                if audit.get("drift_count", 0) == 0 else
                f"{audit.get('drift_count', 0)} offspring drifted. Review suggested_actions[]; "
                "operator drives the explicit Launch/Graft/RarLoader call."
            ),
        }, indent=2)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
