---
name: "rar-kody-w-chain-composer"
description: "Composes multi-primitive RAPP chain plans from a natural-language prompt via the claude CLI, writing a plan envelope and reviewable bash script."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/chain_composer_agent", "rar_sha256": "2a6fe3cccb8c2ae3cb649def409dcbf714fea0e7760bbf0e3a95c989557f84a4", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "kody-w", "tags": ["compose", "chain", "planning", "claude-cli", "operator-mediated", "meta"]}
---

chain_composer_agent — turn a high-level user prompt into a multi-primitive chain plan.

Takes any natural-language request (e.g. "The Weekly Heartbeat
Self-Portrait", "10-twin improv ensemble in sim-art-collective", "spawn
a vbrainstem context per pkstop twin and have them chat about Friday")
and composes a `rapp-chain-plan/1.0` envelope describing which RAPP
primitives to chain, in what order, with what expected artifacts +
operator-approval gates. Optionally also writes an executable bash
script the operator can review and run.

Operator-mediated by design: the agent SUGGESTS the chain; never
auto-executes anything that affects global state. Per ANTIPATTERNS §9.

Available primitives the composer can chain (the canonical RAPP toolbox):

  Identity / planting:
    - graft_neighborhood_agent  (plant a new neighborhood on a public repo)
    - launch_to_public_agent    (LOCAL→GLOBAL push of a local brainstem)
    - rar_loader_agent          (GLOBAL→LOCAL pull of a planted seed's kit)
    - holo_card_generator       (rappcards/1.1.2 holocard for a neighborhood/twin)
    - front_door_specs          (the bundled specs/ that travel with each planting)

  Heartbeat / drift:
    - bond_rhythm_agent         (BondRhythm.pulse_once — local↔global heartbeat)
    - ecosystem_audit + ecosystem_contract (drift detector — pure stdlib)

  Per-kind native primitives:
    - ant_agent                 (drop a pheromone — content-addressed Issue chain)
    - colony_observer_agent     (synthesize colony state into data/aggregations/)
    - art_submit / art_vote / art_remix (submission/vote/remix in neighborhood kind)
    - braintrust_request / contribute / synthesize / cite (federated research)

  Cross-organism comms:
    - twin_agent                (rapp-twin-chat/1.0 envelopes)
    - vbrainstem (browser)      (any planted twin embodied via Playwright +
                                 vbs_rappid preset; identity portable)
    - tick_twin.py              (one autonomous claude CLI tick per twin)
    - loop_orchestrator.sh      (cron unit: tick Bill + Alice + push + observe)
    - push_canvas.sh            (local→public bridge after a tick)
    - cross-device.spec.mjs     (multiple browser contexts joining one neighborhood)

  Aggregation / observation:
    - lineage_rollup_agent      (avg/median MMR across a lineage tree)
    - species_leaderboard_agent (Herald → Immortal global ladder)
    - proximity_discovery_agent (geohash-prefix matching — Pizza Place layer)
    - resurrection_ceremony_agent (stasis-recovery primitive)

  Schema add-ons (compose new plans with these as their declared output):
    - rapp-rhythm-pulse/1.0, rapp-pheromone/1.0, rapp-art-submission/1.0,
    - rapp-braintrust-contribution/1.0, rapp-twin-chat/1.0,
    - rappcards/1.1.2 (holocard data)

The composer reads the user's prompt + the toolbox above, calls a fresh
`claude` CLI session to compose the plan, validates the JSON, writes
both the plan + an executable script to disk, and returns the envelope.

Schema: `rapp-chain-plan/1.0`. Default `dry_run=True` (composer never
auto-runs scripts; operator runs them explicitly).

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "dry_run": {
      "default": true,
      "description": "Cosmetic \u2014 composer never auto-runs regardless. Always True.",
      "type": "boolean"
    },
    "out_dir": {
      "description": "Where to write the plan JSON + executable script.",
      "type": "string"
    },
    "timeout_s": {
      "default": 120,
      "type": "integer"
    },
    "user_prompt": {
      "description": "The operator's natural-language request to be composed into a chain.",
      "type": "string"
    }
  },
  "required": [
    "user_prompt"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `chain_composer_agent.py` and embedded as the fenced Python below (sha256 2a6fe3cccb8c2ae3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `chain_composer_agent.py` first:

```bash
python3 chain_composer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 chain_composer_agent.py   # or on stdin
python3 chain_composer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/ecosystem-grail-stack/chain_composer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/chain_composer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/chain_composer_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""chain_composer_agent — turn a high-level user prompt into a multi-primitive chain plan.

Takes any natural-language request (e.g. "The Weekly Heartbeat
Self-Portrait", "10-twin improv ensemble in sim-art-collective", "spawn
a vbrainstem context per pkstop twin and have them chat about Friday")
and composes a `rapp-chain-plan/1.0` envelope describing which RAPP
primitives to chain, in what order, with what expected artifacts +
operator-approval gates. Optionally also writes an executable bash
script the operator can review and run.

Operator-mediated by design: the agent SUGGESTS the chain; never
auto-executes anything that affects global state. Per ANTIPATTERNS §9.

Available primitives the composer can chain (the canonical RAPP toolbox):

  Identity / planting:
    - graft_neighborhood_agent  (plant a new neighborhood on a public repo)
    - launch_to_public_agent    (LOCAL→GLOBAL push of a local brainstem)
    - rar_loader_agent          (GLOBAL→LOCAL pull of a planted seed's kit)
    - holo_card_generator       (rappcards/1.1.2 holocard for a neighborhood/twin)
    - front_door_specs          (the bundled specs/ that travel with each planting)

  Heartbeat / drift:
    - bond_rhythm_agent         (BondRhythm.pulse_once — local↔global heartbeat)
    - ecosystem_audit + ecosystem_contract (drift detector — pure stdlib)

  Per-kind native primitives:
    - ant_agent                 (drop a pheromone — content-addressed Issue chain)
    - colony_observer_agent     (synthesize colony state into data/aggregations/)
    - art_submit / art_vote / art_remix (submission/vote/remix in neighborhood kind)
    - braintrust_request / contribute / synthesize / cite (federated research)

  Cross-organism comms:
    - twin_agent                (rapp-twin-chat/1.0 envelopes)
    - vbrainstem (browser)      (any planted twin embodied via Playwright +
                                 vbs_rappid preset; identity portable)
    - tick_twin.py              (one autonomous claude CLI tick per twin)
    - loop_orchestrator.sh      (cron unit: tick Bill + Alice + push + observe)
    - push_canvas.sh            (local→public bridge after a tick)
    - cross-device.spec.mjs     (multiple browser contexts joining one neighborhood)

  Aggregation / observation:
    - lineage_rollup_agent      (avg/median MMR across a lineage tree)
    - species_leaderboard_agent (Herald → Immortal global ladder)
    - proximity_discovery_agent (geohash-prefix matching — Pizza Place layer)
    - resurrection_ceremony_agent (stasis-recovery primitive)

  Schema add-ons (compose new plans with these as their declared output):
    - rapp-rhythm-pulse/1.0, rapp-pheromone/1.0, rapp-art-submission/1.0,
    - rapp-braintrust-contribution/1.0, rapp-twin-chat/1.0,
    - rappcards/1.1.2 (holocard data)

The composer reads the user's prompt + the toolbox above, calls a fresh
`claude` CLI session to compose the plan, validates the JSON, writes
both the plan + an executable script to disk, and returns the envelope.

Schema: `rapp-chain-plan/1.0`. Default `dry_run=True` (composer never
auto-runs scripts; operator runs them explicitly).
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import time

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    from basic_agent import BasicAgent


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/chain_composer_agent",
    "version": "1.0.1",
    "display_name": "Chain Composer",
    "description": "Composes multi-primitive RAPP chain plans from a natural-language prompt via the claude CLI, writing a plan envelope and reviewable bash script.",
    "author": "kody-w",
    "tags": [
        "compose",
        "chain",
        "planning",
        "claude-cli",
        "operator-mediated",
        "meta"
    ],
    "category": "platform",
    "quality_tier": "verified",
    "requires_env": [],
    "dependencies": [
        "@rapp/basic_agent"
    ]
}


_PLAN_SCHEMA = "rapp-chain-plan/1.0"
_DEFAULT_OUT_DIR = os.path.expanduser("~/RAPP-sim/chain-plans")
_CLAUDE_TIMEOUT_S = 120


def _now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def _slugify(s: str) -> str:
    out = []
    for c in (s or "").lower():
        if c.isalnum():
            out.append(c)
        elif c in (" ", "-", "_"):
            out.append("-")
    return "".join(out).strip("-")[:64] or "untitled-chain"


_TOOLBOX_SUMMARY = """
Available RAPP primitives (the composer's vocabulary). All of these are real,
shipped, and in production. Each is invocable from a tick or a script.

IDENTITY / PLANTING
  graft_neighborhood_agent       — plant a neighborhood on an existing public repo (additive)
  launch_to_public_agent         — push local brainstem → new public repo
  rar_loader_agent               — pull a planted seed's participation kit
  tools/holo_card_generator.py   — generate rappcards/1.1.2 card.json + holo.svg + holo-qr.svg
  tools/front_door_specs.py      — bundled specs/ that travel with each planting

HEARTBEAT / OBSERVATION
  bond_rhythm_agent              — BondRhythm.pulse_once (operator-mediated)
  tools/ecosystem_audit.py       — drift detector, stdlib-only, --offline default
  tools/sim/observe.py           — simulation observer (read state, suggest adjustments)

PER-KIND NATIVE PRIMITIVES
  ant_agent                      — drop a rapp-pheromone/1.0 (Issue + label)
  colony_observer_agent          — synthesize → data/aggregations/<utc>.json
  art_submit_agent               — open a PR adding submissions/<slug>/{meta.json, piece.<ext>}
  art_vote_agent                 — react on an Issue (🩵 / 👎)
  art_remix_agent                — submission with remix_of: <slug>
  braintrust_request_agent       — open a research request Issue
  braintrust_contribute_agent    — comment with rapp-braintrust-contribution/1.0 + citations
  braintrust_synthesize_agent    — aggregate → reports/<id>.md PR

CROSS-ORGANISM COMMS
  twin_agent                     — rapp-twin-chat/1.0 envelopes
  vbrainstem (browser)           — Playwright Chromium context; pre-set vbs_rappid to
                                   embody ANY planted twin (identity portable)
  tools/sim/tick_twin.py         — one autonomous claude CLI tick for one twin
  tools/sim/loop_orchestrator.sh — cron unit: tick all twins + push canvas + observe
  tools/sim/push_canvas.sh       — git push the local neighborhood to its public counterpart
  tests/osi/browser/cross-device.spec.mjs — N browser contexts join one neighborhood

DISCOVERY / RANKING
  proximity_discovery_agent      — geohash-prefix matching (Pizza Place layer)
  lineage_rollup_agent           — MMR aggregation across a lineage tree
  species_leaderboard_agent      — Herald → Immortal global ranking

CEREMONIES / RECOVERY
  resurrection_ceremony_agent    — stasis-recovery primitive (Art. XXXIV.5)
  Dream Catcher                  — frame-scope contradiction reassimilation

SCHEMAS YOU CAN COMPOSE WITH
  rapp-rhythm-pulse/1.0           rapp-art-submission/1.0
  rapp-pheromone/1.0              rapp-braintrust-contribution/1.0
  rapp-twin-chat/1.0              rappcards/1.1.2 (holocard data)
  rapp-vbrainstem-subscription/1.0
  rapp-colony-observation/1.0
""".strip()


_PLAN_INSTRUCTIONS = """
You are a CHAIN COMPOSER. The operator will give you a high-level request
("Weekly Heartbeat Self-Portrait", "spawn 10 twin ensemble", etc.). Your
job is to design a chain of RAPP primitives that achieves it.

Respond with ONE JSON object inside a single ```json fenced block. Schema:

```json
{
  "schema": "rapp-chain-plan/1.0",
  "name": "<short slug-friendly name>",
  "title": "<human title>",
  "user_request": "<verbatim of operator's prompt>",
  "trigger": {
    "kind": "cron | event | manual | proximity | issue-label",
    "spec": "<cron expr OR event description>"
  },
  "primitives_used": ["<list of canonical primitive names>"],
  "steps": [
    {
      "n": 1,
      "agent_or_tool": "<canonical name>",
      "action": "<what it does this step>",
      "inputs":  { ... },
      "outputs": { ... },
      "operator_approval_required": false
    }
  ],
  "expected_artifacts": [
    { "kind": "Issue | PR | submission | pheromone | aggregation | egg | report",
      "path_or_url_template": "<where it'll land>",
      "schema": "<which rapp-*/N.M envelope>" }
  ],
  "antipattern_checks": [
    "no fake mode (autonomous ticks are real LLM only)",
    "operator-mediated for global writes (push, merge, deploy)",
    "specs travel with any new planting"
  ],
  "rough_cost_estimate": {
    "llm_calls_per_run": <int>,
    "cost_usd_per_run":  "<rough range>",
    "wall_time_per_run": "<rough range>"
  },
  "executable_script_outline": [
    "<bash/python pseudocode line 1>",
    "<line 2>",
    "..."
  ],
  "operator_next_step": "<one sentence: what the operator does to actually run this>"
}
```

Hard constraints:
1. Every primitive you reference MUST be in the toolbox above. No invented agents.
2. No fake / deterministic / pre-scripted persona modes. Real LLM ticks always.
3. Operations affecting global state (push, merge, PR, deploy) must have
   operator_approval_required: true on that step.
4. Any new planting must include the holo card grail (card + holo.md +
   holo.svg + holo-qr + specs/).
5. Identity portability: when embodying a planted twin in a browser context,
   pre-set vbs_rappid to that twin's canonical rappid; never mint a new one
   when impersonating an existing identity.

Respond with ONLY the JSON block. No prose around it.
""".strip()


def _call_claude(prompt: str, timeout_s: int = _CLAUDE_TIMEOUT_S) -> str:
    cmd = ["claude", "--print", prompt]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout_s)
    if p.returncode != 0:
        raise RuntimeError(f"claude exit {p.returncode}: {p.stderr[:500]}")
    return p.stdout


def _parse_plan(response: str) -> dict:
    m = re.search(r"```json\s*(\{.*?\})\s*```", response, re.DOTALL)
    if not m:
        # fall back to raw JSON
        return json.loads(response.strip())
    return json.loads(m.group(1))


def _validate_plan(plan: dict) -> tuple[bool, str]:
    for k in ("schema", "name", "title", "primitives_used", "steps", "expected_artifacts"):
        if k not in plan:
            return False, f"missing required field: {k!r}"
    if plan["schema"] != _PLAN_SCHEMA:
        return False, f"schema must be {_PLAN_SCHEMA!r}; got {plan['schema']!r}"
    if not plan["steps"]:
        return False, "steps[] must be non-empty"
    return True, "ok"


def _executable_script(plan: dict) -> str:
    """Generate a bash skeleton from the plan's executable_script_outline."""
    name = plan.get("name", "untitled-chain")
    title = plan.get("title", name)
    outline = plan.get("executable_script_outline", [])
    lines = [
        "#!/usr/bin/env bash",
        f"# {title}",
        f"# Generated by chain_composer_agent at {_now_iso()}",
        f"# Plan name: {name}",
        f"# User request: {plan.get('user_request','')[:120]}",
        "#",
        "# Operator-mediated: review each step before running. Steps marked",
        "# operator_approval_required=true should be checked + manually triggered.",
        "set -euo pipefail",
        "",
    ]
    for i, step in enumerate(plan.get("steps", []), start=1):
        lines.append(f"# Step {i}: {step.get('agent_or_tool','?')} — {step.get('action','')}")
        if step.get("operator_approval_required"):
            lines.append(f"echo 'STEP {i} requires operator approval — review:'")
            lines.append(f"echo '  inputs: {json.dumps(step.get('inputs',{}))}'")
            lines.append(f"read -p 'proceed? [y/N] ' -n 1 -r; echo; [[ $REPLY =~ ^[Yy]$ ]] || exit 1")
        if i - 1 < len(outline):
            lines.append(outline[i - 1])
        else:
            lines.append(f"echo 'Step {i}: invoke {step.get('agent_or_tool','?')} (fill in)'")
        lines.append("")
    if outline and len(outline) > len(plan.get("steps", [])):
        for extra in outline[len(plan.get("steps", [])):]:
            lines.append(extra)
    lines.append(f"echo '✓ chain {name} complete'")
    return "\n".join(lines) + "\n"


class ChainComposerAgent(BasicAgent):
    metadata = {
        "name": "ChainComposer",
        "description": (
            "Compose a multi-primitive chain plan from a high-level user prompt. "
            "Reads the canonical RAPP toolbox (BondRhythm, ant pheromones, art "
            "submissions, braintrust requests, vbrainstem, tick_twin, push_canvas, "
            "etc.) and designs a chain that achieves the request. Returns a "
            "rapp-chain-plan/1.0 envelope + writes an executable bash script the "
            "operator can review and run. Operator-mediated: never auto-runs. Use "
            "this when the operator gives you a creative or ambitious prompt that "
            "spans multiple primitives."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "user_prompt": {
                    "type": "string",
                    "description": "The operator's natural-language request to be composed into a chain.",
                },
                "out_dir": {
                    "type": "string",
                    "default": _DEFAULT_OUT_DIR,
                    "description": "Where to write the plan JSON + executable script.",
                },
                "dry_run": {
                    "type": "boolean",
                    "default": True,
                    "description": "Cosmetic — composer never auto-runs regardless. Always True.",
                },
                "timeout_s": {"type": "integer", "default": _CLAUDE_TIMEOUT_S},
            },
            "required": ["user_prompt"],
        },
    }

    def __init__(self):
        self.name = "ChainComposer"

    def perform(self, **kwargs) -> str:
        user_prompt = kwargs.get("user_prompt") or ""
        out_dir = kwargs.get("out_dir") or _DEFAULT_OUT_DIR
        timeout_s = int(kwargs.get("timeout_s") or _CLAUDE_TIMEOUT_S)

        if not user_prompt.strip():
            return json.dumps({"schema": _PLAN_SCHEMA, "ok": False,
                               "error": "user_prompt is required"}, indent=2)

        full_prompt = (
            f"{_PLAN_INSTRUCTIONS}\n\n"
            f"TOOLBOX:\n{_TOOLBOX_SUMMARY}\n\n"
            f"OPERATOR REQUEST:\n{user_prompt.strip()}\n"
        )

        try:
            response = _call_claude(full_prompt, timeout_s=timeout_s)
        except subprocess.TimeoutExpired:
            return json.dumps({"schema": _PLAN_SCHEMA, "ok": False,
                               "error": "claude CLI timed out", "timeout_s": timeout_s}, indent=2)
        except Exception as e:
            return json.dumps({"schema": _PLAN_SCHEMA, "ok": False,
                               "error": f"claude CLI failed: {e}"}, indent=2)

        try:
            plan = _parse_plan(response)
        except (ValueError, json.JSONDecodeError) as e:
            return json.dumps({"schema": _PLAN_SCHEMA, "ok": False,
                               "error": f"could not parse plan as JSON: {e}",
                               "raw_response_preview": response[:600]}, indent=2)

        ok, msg = _validate_plan(plan)
        if not ok:
            return json.dumps({"schema": _PLAN_SCHEMA, "ok": False,
                               "error": f"plan validation failed: {msg}",
                               "plan": plan}, indent=2)

        # Persist plan + executable script
        os.makedirs(out_dir, exist_ok=True)
        slug = _slugify(plan.get("name", "chain")) or "chain"
        utc_safe = _now_iso().replace(":", "-")
        plan_path = os.path.join(out_dir, f"{utc_safe}-{slug}.plan.json")
        script_path = os.path.join(out_dir, f"{utc_safe}-{slug}.sh")
        with open(plan_path, "w") as f:
            json.dump(plan, f, indent=2)
            f.write("\n")
        with open(script_path, "w") as f:
            f.write(_executable_script(plan))
        os.chmod(script_path, 0o755)

        return json.dumps({
            "schema":             _PLAN_SCHEMA,
            "ok":                 True,
            "composed_at":        _now_iso(),
            "plan_name":          plan.get("name"),
            "plan_title":         plan.get("title"),
            "primitives_used":    plan.get("primitives_used", []),
            "step_count":         len(plan.get("steps", [])),
            "approval_steps":     [i for i, s in enumerate(plan.get("steps", []), start=1)
                                   if s.get("operator_approval_required")],
            "expected_artifacts": plan.get("expected_artifacts", []),
            "trigger":            plan.get("trigger"),
            "rough_cost":         plan.get("rough_cost_estimate"),
            "operator_next_step": plan.get("operator_next_step"),
            "files_written": {
                "plan_json":         plan_path,
                "executable_script": script_path,
            },
            "_inline_plan":       plan,  # so callers don't need to read the file
        }, indent=2)
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/8W7aZOjyNIu+FdkNR9u9aWqWIVQvXbGRiAkkEAgFoF0+lgedhD7vrSd/34DKTMrq6t77rWxMXuzl5QgwsPdw/3xxwPyj09W24R59en7pzh3x6/9py+fXK92qqhoojwDl5k8LfLaqxdpmzTR16KK0qiJOm+hbGR54YRWlC2KxMrqhV/l6cJaZFbTVlbyFVwLWivwFgW4XjSLLrIWTegtnMRqXW/BCPyXRV8BWVkAZs0iFl7WeUleeAsrcxeV10Veb9mJt7CtOlw8lfoGFPQGKy0Sr/70/Z//+vIpAp8/ff/jE5Bb17PCs0qvWlebwMsaMGVWBtwrRmBsBr4XXuXnVQouuZ6/eP32ufYS/8vif/7PuLeqoP5t8fX/XtRN9f33bPH60wKRL6/2/GPxHPYt8JrPv3/6cOv3T78t8mrx+yfwz/vUvG1e3Kj687TXy69TXrbsbqML2oukay9bXvkxvYlSbx5bAwFR1nz+Scj7zTcxjLDRt+yLxovsLEn97ffsh6jIX2R589GWb8DKqPj82wdL55/KAzuZLe51nn1z27SoP//x+6faCb3U+v3T98WLLGxOLyrDseLmC7A2j+erOyupvS8/C/qLn98/eVWVV/OMn3y3iGqwbtlGlef+/uk/X4CxLtjCf2A/meC3SfJjHz7/vJr/+6c/nrrxJ1VTdEbjpZP6n9+BAPDvp18Ga5Ik0JL5Hdz94+X1y4uqi+JGuf79LElmlY0mKQuFPeusqj2m/4VP//On6T/Z0VTjLz6vizyrPWDWi2MBK5/p8vmDxV9+BMM/3j/99kOMNzge8Evd2mC849X1N+05ih2K2a3/Xbv8I/EfBrhzSvz+aZb5IX6//zDu583/k3Xs4xeAqIVVL7z/HpP8n2zyrSgBzl384f3n7wP31w1/AB/Y7MKqau9l/vb5LQZ+tfrzxUpaj50V+PI076BKp63n5O7z6m//ze7I28R9oMvDnKdxQKNZy1fP/J+IrKz+5c0JIOgfhWBe4e3aP7+TCPKvv/NxHn9ZpHUwO7Wzksi1mle/zv/77RcczOP/Nnc93POq4xzK7yEE1P8/dNUsYpY2//47h/xfC9mr6qhunvsBgWjynLZ5lNZnVf3gvPpbasUeKEn159fa9AWMB5Nf8vgfWtV+jMo6aR9unn9H/vhw8GtJyqzUeyb3gyKAwvRaE1+/fqipjfNSW/4D8bK8f4nq/PNv3yoPCHM8IOn7U8xXIOLHpHklkDJNCGYBledP3+55lP3Qea4Cb6L/8/WPWcX/fHsoOG/sT8KePvj/IK4Of5LTR0AAoC/PSHvImzXv56oMksD/U5y9B9hjOFjiL/HuUW6+zURpdsajmPzlkh+M+H9b9E3Uy48YeHlOfabHbz+FghOmufuzaCRfLZc/hddf5Uv2c5T+yJ6PPz9l0p+nPNPqzz9zAP4y1HmSPffFaj7M+RFMv0x4bM8zQr//jMQ/Re/fTGyiJvlp5oeJr/f+YuYbb65fAElwX6d/mPnLgC+Lf/7rVzl14xUvAGazj6YukteYe5U1D6pfJfwqwioALwCo8/I67Cnmn9ECcOBF9GVRgzAEVLxNvQpA59/JBeMaq2r+gf72v0WpV7B9p7zFLDivXt4V+UH4fvvXL+p6Q+E5zby7VRP5ltPUb3j3Ku+vBvy18wAjCwKv+lNgfdy+twG/zq3yNgiB5+vmb7b+x4AXrwYkBvjur+S8W595Q/PYgj+Z81cDfhXjg0pRv8y53HiPAvDHr9vwGq9PvPtZ52cy/9WUX3BhnvoRAX6e9J9fNHuJsiTKniX3x7JPiAOlqM4XM68FBWnh5tn/aBaZB6hgkwMYsdxHgzib9kPox6IGaNWnKAPEunXmejl3e49y8vKKACCk5n5v8XuLISixeMCStQijIPyaeKC1fPQ8b/0o6KJycPfPbe2PjvbbDHIaKIY16EfHX/vaOWrBTi8+e9+Cb8BwDehueF6cjAvOA7FoewCPMhX0lF/lvGoqK3qluyjytenBIqBzBfEPUq320rkWg0t1lH4FU786OXCRMyv0nFIXVg+0sRadDeQAF3jpwsmzBoTI3L0uirhu8mLxEDs3z6EFTAHOTGd7moVlg0K22FWAaIyP+jGPcd46e2vx7wrk4teH6V9n02H0G/LvH+3480TAnjv1Poyc8NH7/579gKx5/x6z580CY8CSeeV6oG4+CtTjwluaLt7TdAH9nr1F+9c3MFgEIHHqbwvpwe5BpIwLQK3yx1HBYyc+spf5YOD37Bmdj9h5EwdiLHs9QXgeJrTP7ZTelgP9R2TN2tjjbF4UZN8fAp4BpOr7Pejp1OeBxWzYf4E47QAyZFbb5F+fKjwDowlnvzQPN/u+N9sVJLkNLAEA2XjfZvK12Jw0Xt5oGqucVBCeCGKt1g+FNh3gfA9bPnpzXvU1pB+WPIPy8+O6leVZBFLoeQDT5Hli58Pcus85w8+ZEjXjAn6E8Hy48koAvi6CyvIbgCogHey8CvPcfU2XxQPjm/nsBrjr44DF3F8titZOIge4s8h/exMG+p7MCV+a/OV5900UECZIzEYAKYiusb0g0RsBCKgBS/GBqCSfNX+P4XdxlVW9JLnlvqfw+8/np4ynvIdoIC5JnuIeeoNNrAGG/I96EUfNu8QwT3LQQVfuC5D3GhSvEudgn+/UIMzRb9hj6Pz9UQCtnxwAzxn1LtOvQMq9uDkA5xoEc/1By3lr7DZzk1mb+R78DAmQ9jPwPNLAs0DqvG3LK4V6RwqwY24V+c37dtl55r5UIYiv9E8++UyDW8rjzjfgC9Aj5ZnjvaHew8UPdxGvcRi+rfFuCGgY63HegBfQvkbN3BK8X5lhpQLpufj80AdkRwOCeubuT/lFW4G2oXGTyH61AQT41xiA9AyRM4T+iOR3Y4DNf97YN2PcCgAX2MrQA7icZ+92POAta75argv6PkCJFnxdt6/p+G4JAMo8G19yG6RK91P0fK7HDOxKHU3e66hnQj6BH3RcFmwFQeUFj96rht9FAme91K0NTAB7Mn/pcjDr+bHy0mgAoufbdQ3mwfNN+HkZpOhPyTP75F3qI+ZB5aqbl7fCAT9sBMDaPuR/0BfcAWi3+Ox77oOEzaehNdhFJ3x1OVPldf01rwIri+q5FKTpD2fPMfvX3n6E/qP4zGDfzDD/jvL1u6ofasxnu8p74NrfXufPhfAt6R7FBlSu3I3At/l4V06sEeB0EDYztP9vOWFn1y+zQpELQgbY1/zXInrDrwJUzBkW35VqIid+mZf8Vox/MmoOmhmWMxA/bb346ZzJiR/18ac0TvK8eMmBM8EmPIABNHKvohyQ4Ys2i5rvz7l0BKAGWmwAwnng9wPIoMVrtL0LnC8DrMk6q34X9SrwRzZirzBqgyoM2APAYm9Gm3mZH9H82FYX1C3H+zbDyLf0/kSZzw+eUsw177kjb+W/XsyN6lyCZjd8jL/XUNn8CHIQV0/VH9/e42WmayBcXipAOtriY+R8troAfpTKbCGKysJ6KDjj+HMKgDfvhxtmhSPAShNvBnI7n8H3KewzB8I4cRdPRyz4NJ23N3krlAnIcRBj7+6s8mFGkBG03rWTg7Qe3+QEXh6Cmg/4mueDjAMk23mU31fMkKNpeoQh2C0Qix9kgvhqq8p78MYXxwMJO8PGq1SAC3VUfwW3H4v9ALBXF6qP9nUBtPwKkAJEybM2P8rl89nHA9/n7PXmpht8iCoAnCASq+c5Z9E2v33/UexAEj6R/esDv+c8/PK8/A6DH67NhPAD4sw3fhL1A1q+vgPK28DFrxn/0+SPdfDzeyGc0fFhu/aRicwM/UlOZh4N6u0rk4Ye116ZyMw1O+/Lg+TPkeIDzwOO9u9nVv77kZaAdM6WPFjjqytnCc8e4e3M7rnSfHL45ZX8/Z7Z+dPNbwdZP7PBNx4I0D2q4y+vT5HmLuAp6w3pHsTruaff/5r6fltsPd8CGbf4twuCD7DHx9HXv9+3vvqJDoL79evq9X/94KCPyw8SDrgvSP2oScbf5gdYM5oA0v/pewaYzJfHacOfH1zNz6isCtwAKFHPj7eAr4HcJvIe3161enx8avrpezOfjfzy9K4GIgDqvBfVj+ovfmg/Q0QF2EsNqPcm6a2xfpy1zNo2YzGrZ4P99axs7sFeT8Weq39czgDRO0fCc8N+7NS8i3917vhB/Py4JAtm6e8PAH6yDsWQ97Eg2j3Qps+DPzxx+VUd7UNHAML1bzs4oLD9HufuW2f4iIm/0BCs+nZg8en7P3/S4F/vg3P7DsBm1hA4oHk+a/zjE9gLa86t1w29P/EIDAf89yuAuvaRoGDJmQ8/wAnc+3+eT2bhv2p1X4fWoYUtSTAWs0jfwx3HsSkHs8AnmyTWwIcEsnYd21+hhO9ZiLdakYht+4iHW+uls6bWy+XKpwiLAPLqvK0cb14HYOC87w7io+QapXzPW9sYhpMI5SE+viZXvkV6OOa5FIIg9o+pM+95temp5OyyR4UHRdOdbX817Y9PQD0wkiNqfvP8YWDo4uA3wR45A1qiEsIb1KllDvTkFtWFDPx0qJSSyDIBUnJ3ad6Y81nVFH7Fs8y9VzIlx7kl2IIiamXhIsdjcvZ5BlKUdZCNjJxJ5Nk+b7bx3bbMY3sNj416pFeNnGVbEjYnH4/9eyjgMGtOrJUdsIN8KLzRHoiEoaKDcVOEjQltfZW/MqTWMbCq8KWtXAszQKSwKnlil3CMRlEYpB5O3qHIGA5HbKhVpMN40OxKGtgiZRpx66qXrRcJ40VUCpbP8xURBJhLk3ZSihbRFDGn5KQ5Kqqa6ELilVtcWGVZdKMve4ZGunDqmHYzCRovkfxN26w535PyVFvDZUYc4opZszY6aP49X904k5lG/2R2a/Pe88llCS9d2a8y36CCYAqdSDvqqnortyyu30W0PMDIZBrqSIqTDhFdfKSPK9U5SWvKuyldEsodc29uzq5EVUMK7pFhgBCiGoXxaUY7M+iG7Bu5Y1eTUGd2r/FRPETa2UXK9mBjLvioVuQ5uQ4rtaVEulQGiBGX+x7dyxq2WmPduo68rHTzM+ERjkopLrXdr8kYMQ2R9Iu6uZSpllLD0DUK517kMVwiyPGW5WW6OhJ+Z/KIAHFBa2MczSdUhrQik5sqGet4I0rRymAQIeWuGjwNdAdtwsYZDQ13M50VJK12ub714qlEk0yzkv1otK5kTpG3nBJcQ9Ntepl2+9Whww6brW+B/WdT7nLP+bhCnZvUsMEJTWJeObb8nogV+YS3TA+r3XC5KuvaQ4zDQR/OCOQEPg4pawUg6mjesiIghpNLynCGL+27JNT6AV8RBLpmu5o4q+IZEBKIrO3REG+xArB3i+ymlc4wBjlFclvWtRFfl7Z601iyJlRhANdHIqjWGsrGjL7pIqFYySimXlJ/cvcNUZhSdpK9/Zk0iftSudSkbbAjsoxjwd+LxRKd1nwdDn6sxQ4BIRAJnXFeQereUZFY2yPLq0kZx6TARItaaQrrFvX5qF2YimBuBe0dSZc5X6/Lo3YnBz5h2ksxdvRpvw+uJbeleSRieyQltdzsqDQSTwGxUqyTuC8jRyalzSAI2HhZenDnxbgfMNeSuRHJuUxjQ7MO8T3e+JriOHDSJnl43t2KlQiAbY/G9aQcSAn4fkf2/gify5E/0Ns6DQyN3ntc5W7kTTeeJFBHjSCMRJ0aGdNZmupFwVImFQLlbA2qczvtJKv2XUlBsrMXH3NSH+gUi+URz8VbyBeyGdtDeHHorr7us+FSCHv9SjuacIv3miJLGXAy0hCT6/ua7mQEvGTPHbrjudwAnPV6wDLTxqgmOLNXI4hvsCndigOb1n5B7/hAkW68Z/jXhOIOkMfdCHmgpG1+i2CYXK+o7YE4VeFub/S7aygYjpj05hlt/ZEa6UPch8pkaOmJRzLSb0A26Spx37AouodYDcNQuq/Xl1o/2zVDmKUBESmL6LBqH/Zp7rM84R/ONtczOzfe0tLFri+FTKThkdLoZo8WQ82SKTOtZd/HxnyjWArpcAEp+nCnZRWxlMyelEQ6KYQDRm83bqTfiuqs5oJYwKrRpsFSWZtxv2mKIFFLxrjuZEkQLic1rMPugu48nZXD2K80ftOska2wsslI0V3Rpk3ZW69WQe6fXU/b3TG1XXogKGknudEVPPaTdvI3xv2iWNuGbjVXEfbDpl2TULYO0UbT97sp6VmqOEXCqUWV/dnqVYM1Jv8QheOtYLvqtiksxJbuDPC8yeOr+/mMHqEU1BBlEowjAsNS3A3N1aD9PQNrBx+iWPLOCQPGFQyrSluqT03oul0vV7Rd8iJfra+3pVX398gWT/WIe4QRRQzvDY58NIIO4o3TtO07qO8nhaFbPOaj4bKZVCYc+7jq7ZDhxpLg1e3yYu0nqoJY/6oupVOGrALGdVAe5y6Hcl/vO9RLE85CcFDaCJE675FhGlWGOR45MtT1XKX9SnUDLmw2JrnUtBPvi6tUBME8dpfrEcErpC4dv+93FR5z1pGPRtPzb0bInrIzTQrMJlreqoOxnqLtmb+WMXWLc5RxxEi+3+rWOImcYRX6icLTs3IsDopzK66rg5g5VXrGnLqPdqtiZNwwnS7OPk3UlaNebfKS3hpxiamGt7tmW+8cuHzfV351pOnMsWkaOyDdlWUbymZhdJATdgJFZivRlpxorGIo1tVAFGjfXvmYZJaUUXDlIITsjanNG721pkt6PNb06eiYNDIeRAJxU29f+sUYQ6FiRL55Wx8tFi2YyDFIQj2elysy7kp1wI4bjDEHAfGKgeKvhr6Xs+h4BRWdPkbxzavtCk6HiOjV2+4Y+5vLTRWObKJ2XTKdR8UnbTUft6Fgw6boaAmTnnal3nXKgaMTP4DuinA8lOcNBmlXeWNddEdSTyJMVTajSGwea6Im69t9fVlZaCtyaCc6N2HguGEUFZFz9EzWdYVZ3qIYFpVEWNaWlstsXJRpYa3S9mor/fHIbhyh8JDc3Cur/YEQibHU93ujK52+9rmtyqKaJDNpvt2b5Jkv9oNhZOJ+mcQstDwPx9hja6jDO8yzemkC5CckReuGJpeNlZRSH8OHIxOQLL9CPYVseVRAld1xZ9t7zhq2G+1KjrzVMwritUas4FbnCpPhmtUGVIQjSx9CV0mdzUbXvFzBOmSwne3VLVe1EzuZL3XFsPeM+oZqtHHZ78wm0stuqwjX017Ul7W0ugI+uizsItOP8kCvOGl1r6M+tksk53gzckW94+FlasX3cmtRSkyJEAHisdmEObkkCxzvOK32y/isBm1N5cg5OrNVzRyUpmSKSadkCvbvSLGXy8a9xqhfJfElQs2KuhRKw7ik2kpVYcSoWlroYSewgCUK3titmvPaOVfSuQuM9uAy+2bb+j4l79qta7t6uDNpwtZHlWwzwHL5+yrxlFI/bgl49E4yVh6TvLlszgJvdtPaDjQ/h1Bv6jcyI6wTKEsTW5Dl2ssu8CBdzF2B9EaGbRSMF4v1LqZGSwIjzNE+iqe766ucfeQ2gHc34pQnsJKf2bVFdah+zjAO3h+vNyNJdTMkrLJLICy850MWHVplKaTLZVGerpN7NqxBTodQLN1KW0p62ieApOW6he43LVgRPzu7bb/OuwzbdzUuXjuLRvvMbALroN6LExGdoX1A7gxLVnJz2Bn3Ip+gpqiRK5zqmB3FAmA7p8Q6nleVWJ1yz77CulJoTXhnnQrbaLvqwovQ4WyRCpEF7hRajnnzDsj9IIgbGeMx4eoj8lGnjXKbnrj2xK/qAkun1N75Qqp7kjyhSLWZhhu9TFOM19VRzXva25UTZAc4rAC6xVMpcz1BkXFRVPcYEZGyUX0p2ilCXrtYkLBg7TEMUd1cn4ZGmoTTpkdW+b2f6tW+mAiCkM0eEumtCN8Il5ZGnEJhEQ8ACVj6cJXi3BqVRGFz4dKK360Jil2B4qtPKJxs7ysLjnByCWrf2drD64CU6RR1tzA89R4bAOoM+COlawINH1Of0daiJV+kElN8B0DP/X6aAHZv16S3je5bcjVhbtfeKPAfxC1vJLzKBhyXhw7ml8XA3U8+lYdYOwKe1ulUmqIOqnqR6wm6r0EcVamcnq+Pg2VUzAEdM+FqFpN3HpmzDYXyaTipwoXeZCRprnF6O+VbK8eXGDZOzljcExEN9+ye0wp5tZxgTBWtUxtJxJJzr5HAG6h6trWIV/y1CU9UHCaujuw5PHa7lJVtz1ySXqeN610D6qxNeFuaVNH2GO9StJXG4FLAFZYDLt/waN248f06ChbflXe5XsdLdgoSi2lPJzXqAzGcim18dDPLvqdRvdHOUInthdNdTe6KsmFaqLor4rSyrRCD9iVvyzgk8HlZU/LUL5mWB9TcnjiIEMfKXupWpclxrYf9ugIpc7k41/ResPJpQ15gtdinGDKiQ+VYicqeLRRaNVk0VHp70qeqD4lUv1ambkVBfx3KgNZtxBEqtZn49OqNFn4MpuUqAV0pSqRMQa6yZSrj7pCATXDzU6MkuE4J8BHsWXMhZWUUp4SSaMi/DifJJCAuJyluSXjxAa1KOFVXJtageot2SrPDRjyN0pIgd+PpsiL5VZFddvVQtBLJ2Rp2HUt7MwVkqcaqzx1P9Ard5mFORKAr9L2c5LcKedxLCIm0uySTl2ulplsOP9KkeWGCYFMgJ2WN+1xBUmzknoe1u3UA7MtbMtYwsfaAD+08Y1Z+gZ3UxsEtHgYpJN/Y0WrtNV2Ram4k1EhAuAGfYjJbLQNq5CAAopRZNGlAU6c+vx8984iX1XkvXktKwEs8kaPrLfZqPs9ackjIcnDxW2CWJLRWNiSy4fT1RKwV6yZ7MAznPtzHEwRBMFzXcNMjyhBcMB3bL1VyPseoQtLquxO/joukJfqLRYgOb7AsexC3J9tV+AuxoxVEvwtxPG0dea+EgWRHeGVeBB6lGh1C69j0yBRPkIOWpKKfd8yu6cdBJXGj90JElkjvXhFWRo/SnTJp0meH1BPWFmuh7BkK9hE+bI60oldMEBHiTtsmVoLelzrBZ21cpaf0qAASwkm8slemG+iPjti9KAmJ2Etjc8H7EKOmM7TlLucEoRnLABnHwmagGeuAS++5J1zLzYY62ReVUAi81jpmqyOMTkKp3maGUUYX5sTRSpXn1ElHlYMTiUiAKTQBlcC7+Q22ymaovdy8SG4tRsYy5EvYLB1u6KHu0iuHhDpt78tKX8VrRJQT9Y6f6W2rdVPoJ1FyEKNrFJjySlTMs1RA1lGP1+ctGwfmYWd4cADtco8bSOceODGkbEGzUDLhcqNeq7NLrw2+Gegk6yIMg2DZnyxoKcR+frm29Jkr6PG2Mm3VuNpYda6bijzv5avYE41e3CN+I0SSO5wY0iFjeJeuZZyItv052QWVrFEXmnLwO5S27Y2zmWPjBmuDzYd6SVZWRkG7Tj+y3eVcI2bE29pOP4YMm+1up3KF8fcicyO8vjdQdLlbO7fq6vt5KQ+tdz/1ro7O2ekjmGmKS46Ptighb/Xcud8p+KD20z28b6VWS7kqXONpqKlOgaeIpV2loopjxBpgSt307S1m03UsAx2Kq2RX8mUtlfsxpTa2HMtbp8pPCox7lZyhLCA4msvjUjV0dz8kZFdbkr4Sj6Cf7RsBr/ecTgX5kKgFvt8iJZT5HZ7tQ0mXcNVzMcAfqomiV/DFFro9oUSnPSvSpXvwAYu5VoPGINc43kWrmhwZGlW0o7dS4YS5Qycv7J0WrduNFJ+oEwQTbL5TjgFEawjWV0irdmtArbJNxTB8NtmZcMoCIVP9s71ZOVyv6Rsc1DyB0XMm48IJFF/zxI42LCiXu5ImpzPhXJbyvbprh1Ha0rpw5hIa9h3Q/dBNFFAHS0KEJZqK29y+VjlxK9fhhkw2HbdfAZhbCbpskw3o76RcO69onwioE01D2aGgxghoV1zq6nImnV3XSeIEKv8NDo2tu25zx6hrcwiD4Wo2lDDJDCYPMX8tyItpYLAod/cdZR+6ftOrPn0NMJnmQYiggaiHzYXy9MRXL1WblJQoX/gBqkHZ2a5vBUq41qXeGlPrE9VI6seS5RGVvlS2fFXgc2CxV8tVmT0A1JXocZVqBEV+F/obnPdZi1PUmjy46GSoKuWo473MhM3ZuYOwQg5SNZZhxqg7riRj42j3p7VTKmUI6XtdEHJSugcGevJwZi3crEO0NDUhHwtYb3dnxK1v2o3jUOG4cwcj5M4HssFyysWPfY9oK8zTkfJcePVSLUSdVjNHuBSloMR+1ErJtGbQbjya5kFcy7os+uguMCelqXShOl007sCk3RQDDrxfbgbVFYehsva7mNSDyx1aV7J/CMKlPxwbiuJFgGprGiOSm1CJB0xNqzgDGpu+Y/vdGMEIYcR6JwDeHrcJS7W9NiqhmhxuZKJhro8fsdzkhbNZXKMldMs73d1eDj5fqhzNUcphfdrrQ8GeS95iG9SAGw+bARJUGotWgwhVM3yiblnfHpKDXxu1w+H36MDoopIdXFveVmjoA7aI1QOOjk3eq33cpu4Oo0H4Gpxh5xIq0ntSGIdj0EupxFE61m9szEcc5BwXLLkz5SKocxxaF7semiSlNItINY8bgbielyUkT1Hg1auA4MYds8yTymybDG8iZEufNXV9LO4caAvP6jGgrnt6R110koBBUvFYJEIgOffjRB8IFAJpbyToEi10GWcHjq5XmoAU09mOyr5NB4Y83eQaH9JgXd1WYaTTiqTkZdVXJ8iGRoIx0IvDXvdrVkVT/lKCBu54ba/GZmfiZzfLYS9pva1i3vb4lW40WQyJa7g8loEZIEMRl97K66TxZCwTcXfZOhyzNKdLsT7BKJvY6Z5ygwPKwA6krLRzE8Z+sec56YiMKtrca6aUyvOQy/f2FB0LTKpAL6Zgji2nG4Zd0yN14SZqNcXqKFWIPtbyBuvqToaXQkLo7X4Q6UN+ZdWeTISRvRIrcRhVIzsNFgJB5PqEJ5ZEj8yKNKfl0skSc8Dg5UG5dgnveBqzv/b6yiHuxZ3WUa2ziKWhC/FWQK5Bj7bLIiTJe4e2fudWvr+sVuTKgsQpiw8XWgFEXkAAT6Mc7mYwSGpeb6rp8Eg51LeAJVkldJKk7/vbmbGgW1Hq1PmuXEZDCemtGVbcTrB78m7Y2Wrn3zyOPZSWF8P+zTorDm6WaOhpNNMxR1kQujphMighzKOmT216anu9uayzFhPK3f5yvmHeUmf9vkIDwCnHcluLdmkutxc95Ca6b/mWZgEZVmvkvmdYA79M8GFVTGoSb7M83eJxOR3kGC4aiLxXqZ8HvM77aSdvOiwDIKjWCofKGoqt1gcvoc69tZL7BHaawl375uEm8PYN0d0s3lO+p0nIpGVVsqNbIrkwdoqGpFgK7KXXc+4Waq1a38ZlT9KiAEX9KRuE2wpZKZytXJS8B72qLzbTKhNxl2f2qeNiIaDlBkpc1QCpLoizNuljg/iuOS6RQTSSLHb9nWPkZKQ1iL4mraWJHhJOPWMZVyc552tyFtv3ZO1RltZ3a4rGuezmRqR6Q9zzysi49X5JbmLWG2U4TSGfFLsdvsWRtYv1uNBiBq6YqdtVOK7gMMQQhYLKcpqv40uNO129wx1878eZR/Buf4mTi7ZDZL4y7kQv2pcDdtHgpS8rm0sGS6qCNPiUS6PGLHcHS89MYxWq1WG9d8b1foySLbZycpTaWXi83Weun8bQBXJJXfem6YBPXp3ZxM7a6+JZsreAE0g00aXwbitYNJFF0onF1Khp+fMdNnlrSoy83p38dQl050q+X4dZXeG5GKlD6Au1Q6E0hW4DxPbFrODDy4qA5XDv74yBGS47a5v4F/JUnU7YunPqU0smzJlcIleJ4uTtdm0eE5zNa9i0OgfvTLtZr0Pm6KeZYl5zSGvPAyBABNbdToJwOpwGYZXfYmon+IVu7kY+I8j9jQzVrFvT8EneYRSeaJSZFP69P6t+CNsVxDfcbrV3oiQbVDWvoYJBpiV/zEy34hrnvs/IbYwEoJOhpd1a9Ov+gBcmxCC2h+vqtpFS+ygYrM6VqytFBBcYNwB3r+iYYiK6zmmYMkTWN7bR8iwy4oBU7P16oRwJhq2GTjmFJ+JTrHDYEp3uLBwRw7AOxSJAuALxeXGM6oQ+UDipEnYtmFd3Km/5qNzPpMpIbGVTtm5XsH483emcAw25hR+MZAg9n8bp2rytvZV/NO9MeROdxPVWbkOdG4xSEGi3NANWL2OZM3SMQcudNUz5/hjzay65nW+kRw7rdBCQJZbG59vJOAsIEoXHkmOkiMx9QtgyKLstJYgGmFZKKLMma1si4AY+MkzN9TmibldIS+xAYKW4Al0SsUOqYnM7hRVDmGSOLjN5f550UkIuFAEwwBNSp6evvLflcMCo0clFb8jZyKhgWVxuCYk6DObfkJw/bDzNdkrkdjx2FHa0L/G9Kq4KuYxvzm2q0gnDDcK97ztczyTC0XctE3WZBZp3qxRvO2HoZKUDOIOtG2RHi2NWx1efFbjqKtiUqwKqJjNbH+nH+wrvu00B11dMGNH1HrS11OlsYkuIQAU3aRWQyBzmO4m8c9ZO6I+EB26P6nbZcoPTcJCqbbwiaHc7BOJzrCpZw09PPBcgDHYqa8rYsMrSI0BBE7ZNw1Z7nS6uAWPIHcpZaXRGEHJrQFJ4E/0dO63rpswPyYRCB7jl/SEftaPvri9isbwZtyPklbZsMaps3Q91lq4Syh0lUPynclkHKdmApDrBAuBLWg6rqWunNYl3iW3UKrqOSQK5hWe/J482mmQnQTZErJE6a3fM18hWxcRDZJhaouywZDBsbSkNzb2Ey1Wl0V2LwRfYkH33QPgStcMPIlvdmD1GR6fLqZkkzkfJu8rUS3R9tUXYcC5T0S5X2o1aNeuCc3HTOSRgQxzPMkwZWi2F2/KKrTLoJE2EEfb+PVdziIU7OpUmLIu2Ne5imtgUdWcPh4t6sg+MdIhP5SVTjRttsZQWOYnpnyorqE1xbckhNFjbAsevmrUE1bIrQXG/NWVJn/1y1disFPA+vFVg9zgKULMDffpWyuvSLgnF9tbYoOJuYU6DLLnSCTIyaWWe7cnY70+cipwPy0KPr4e933TrbicCQBBPwoE/G8y1PztobnKkZ9CaC/GaJ6bnmihQ2IJZE9716mWVKIXX6Io66dnBIO6RhKYrtuzgxi6vpn6d6nCvjiKNLKFoX+TyudNkO9CpPIGXRy3fnO6wgh1z/JgghT0kTn6upGRfjwribWF8SQ5qSBTahtRHL9klXtRALBqQVaHsjZZdOkuhgMljEQ4Nkw9gq6EsXIuF1yFrz0ytuxGtmtOtzC5yJ9z56pSwBUPyeHbpIqte3fE06mwx35vbVlmfVIaoeQ6vzpxG4rdNL+LTvb7aEsncDIyAch+hBgzUIYlRVmY4rtC6ao36HsHuas8MdzSwVk0DGkak1qet1MQZqUIwfOLHLMQxHAqvTOr18Prs5Ov9wdTMPdVRx2vZ1QK3BABb0GaM5drRvE3upk0la72710207pfFKtjUd5Tr1qnVcMYqv98KaIxoXWT2Q3ZcUl18zGyzha/h8YpbB2LQ8ZN3l5XLmYkn6pj4oy4tWfaAE466GupayKY0109JCq3x0ijJu3XCBKMZvC5tpHzsHRLEtGnmbBItyYRSDIEjx+sOSiD8eIAo8eatDNDLBMrokelQmuve6yBTS/fuakWIp+2Um+e6oeIRKlGt1PlEO8r9kgUFKFQ7KktY5SjHtzQ86OSlALLzsd7LV7juxBy5XOb3Xv7x6cvj73le3wP7q/d8vhXj/H7N/2+v+TzfyMk7sGbmePNrTPPLfd8fa33/OwX+9eVT5URg+ec7SvPfQL6+5vN8Q+n1LTrnxytsH14p94bm7X23BmT6vOTrQDDuMfHT412pbH6Xdb70eF/wq5NE4Ev+5z/bANfmd6lmlbr5b1sfL1EBtb6hn/7zvwBgiDA91EIAAA== -->
