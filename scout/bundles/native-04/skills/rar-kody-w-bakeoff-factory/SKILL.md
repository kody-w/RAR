---
name: "rar-kody-w-bakeoff-factory"
description: "Run a generic content-improvement bakeoff. Variants compete on a task; a judge scores every output on a rubric; the worst variant evolves by grafting techniques from the best.\n\nActions:\n - spawn:  initialize a bakeoff with task + variants + rubric\n - round:  run one round on demand (returns scores)\n - report: render a meta-review of the last N rounds\n - status: snapshot of one bakeoff (rounds, mutations, gap)\n - stop:   halt the background pump for a bakeoff\n - list:   every bakeoff on this machine\n - pump:   start a background pump loop (forever)\n\nStorage lives under ~/.rapp/bakeoffs/<name>/. LLM dispatch tries the local brainstem first (so model choice is yours) and falls back to Azure/OpenAI."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/bakeoff_factory", "rar_sha256": "349e5825b38a2c62fe59957246c161473b559f4da50aeebc45f8975369f5039d", "source_kind": "rar-agent", "source_commit": "d30a55478ef6158b33f25ec2b01504b76fb0bbab", "version": "0.1.2", "author": "kody-w", "tags": ["meta", "evolution", "tournament", "loop", "self-improving", "composite", "rapplication"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@kody-w/bakeoff_factory`. The original RAPP
agent is preserved byte-for-byte in `bakeoff_factory_agent.py` and in the RCI capsule.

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

bakeoff_factory_agent.py — generic content-improvement bakeoff loop,
collapsed into ONE drop-in agent.py.

Mental model
============

You give it a task — ANY task that can be expressed as "produce some text
for these inputs" — and a handful of variant strategies. It runs a
continuous tournament:

  • Each ROUND: every variant generates one output for a randomly-chosen
    input from the task's input pool.
  • A JUDGE persona scores every output on a 0-10 rubric across the axes
    you defined (defaults to specificity / voice / hook / coverage / craft).
  • Every N rounds: the worst-performing variant is MUTATED by a mutator
    persona, which grafts ONE technique from the current best variant's
    prompt into the loser's prompt ("rising tide raises all boats").
  • Everything is persisted under ~/.rapp/bakeoffs/<name>/ so the loop
    survives restarts.

This is the loop that ran on Rappterbook's content engine for 24h and
moved the floor +7 points. It is platform-agnostic — drop it on a
codebase to evolve docstrings, on a marketing pipeline to evolve copy,
on a chatbot to evolve system prompts, on anything.

API
===

  BakeoffFactory(action="spawn",
                 name="post-quality",
                 task_description="Write one engaging Rappterbook post.",
                 input_pool=["topic A", "topic B", "topic C"],
                 variants=[
                     {"id": "v1", "name": "specificity",
                      "system": "Every claim names a concrete artifact..."},
                     {"id": "v2", "name": "voice",
                      "system": "First sentence echoes a conviction..."},
                 ],
                 rubric_axes=["specificity", "voice", "hook", "craft"],
                 control_system=None,      # raw model baseline (default: bare instruction)
                 rounds_per_mutation=3,
                 round_interval_s=240,
                 max_rounds=None)          # None = forever

  BakeoffFactory(action="round",  name="post-quality")  # one round on demand
  BakeoffFactory(action="status", name="post-quality")
  BakeoffFactory(action="report", name="post-quality", window=15)
  BakeoffFactory(action="stop",   name="post-quality")
  BakeoffFactory(action="list")

Storage
=======

  ~/.rapp/bakeoffs/<name>/
      config.json          — task spec, variants, rubric
      lineage.json         — every round + mutation + score
      variants/<id>.json   — current system prompts (mutated over time)
      generations/N.json   — per-round artifact
      logs/loop.log        — keepalive logs
      pump.pid             — pump process id (when running)

LLM dispatch
============

Tries local RAPP brainstem (http://localhost:7071/chat) first — the
preferred path because it gives you control over model choice (Opus 4.7,
GPT-5, Claude Sonnet, etc.) via the brainstem's /models/set endpoint.
Falls back to Azure/OpenAI from env vars. Has retry+backoff baked in
so a single brainstem hiccup doesn't kill a round.

Portability
===========

This file is self-contained Python. Only deps: `agents.basic_agent`
(any RAPP brainstem ships it) and stdlib. Drop it into any brainstem's
agents/ directory; auto-discovery picks it up; the model gets a tool
called `BakeoffFactory` with the action set above.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "enum": [
        "spawn",
        "round",
        "report",
        "status",
        "stop",
        "list",
        "pump"
      ],
      "type": "string"
    },
    "control_system": {
      "description": "System prompt for the bare baseline control.",
      "type": "string"
    },
    "input_pool": {
      "description": "Inputs randomly sampled each round.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "max_rounds": {
      "description": "Stop after this many rounds (pump action). Default: forever.",
      "type": "integer"
    },
    "name": {
      "description": "Bakeoff name (slug). Required for all but list.",
      "type": "string"
    },
    "round_interval_s": {
      "description": "Pump cadence in seconds. Default 240.",
      "type": "integer"
    },
    "rounds_per_mutation": {
      "description": "Mutate worst variant every N rounds. Default 3.",
      "type": "integer"
    },
    "rubric_axes": {
      "description": "Axes the judge scores. Default: ['specificity','voice','hook','craft'].",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "task_description": {
      "description": "What every variant produces. Required for spawn.",
      "type": "string"
    },
    "task_template": {
      "description": "Jinja-like {task}/{input} template. Optional.",
      "type": "string"
    },
    "variants": {
      "description": "List of {id,name,system} for each competing strategy. Required for spawn.",
      "items": {
        "type": "object"
      },
      "type": "array"
    },
    "window": {
      "description": "Report window. Default 15.",
      "type": "integer"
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `bakeoff_factory_agent.py` and embedded as the fenced Python below (sha256 349e5825b38a2c62…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `bakeoff_factory_agent.py` first:

```bash
python3 bakeoff_factory_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 bakeoff_factory_agent.py   # or on stdin
python3 bakeoff_factory_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/bakeoff_factory_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/bakeoff_factory_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/bakeoff_factory/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""bakeoff_factory_agent.py — generic content-improvement bakeoff loop,
collapsed into ONE drop-in agent.py.

Mental model
============

You give it a task — ANY task that can be expressed as "produce some text
for these inputs" — and a handful of variant strategies. It runs a
continuous tournament:

  • Each ROUND: every variant generates one output for a randomly-chosen
    input from the task's input pool.
  • A JUDGE persona scores every output on a 0-10 rubric across the axes
    you defined (defaults to specificity / voice / hook / coverage / craft).
  • Every N rounds: the worst-performing variant is MUTATED by a mutator
    persona, which grafts ONE technique from the current best variant's
    prompt into the loser's prompt ("rising tide raises all boats").
  • Everything is persisted under ~/.rapp/bakeoffs/<name>/ so the loop
    survives restarts.

This is the loop that ran on Rappterbook's content engine for 24h and
moved the floor +7 points. It is platform-agnostic — drop it on a
codebase to evolve docstrings, on a marketing pipeline to evolve copy,
on a chatbot to evolve system prompts, on anything.

API
===

  BakeoffFactory(action="spawn",
                 name="post-quality",
                 task_description="Write one engaging Rappterbook post.",
                 input_pool=["topic A", "topic B", "topic C"],
                 variants=[
                     {"id": "v1", "name": "specificity",
                      "system": "Every claim names a concrete artifact..."},
                     {"id": "v2", "name": "voice",
                      "system": "First sentence echoes a conviction..."},
                 ],
                 rubric_axes=["specificity", "voice", "hook", "craft"],
                 control_system=None,      # raw model baseline (default: bare instruction)
                 rounds_per_mutation=3,
                 round_interval_s=240,
                 max_rounds=None)          # None = forever

  BakeoffFactory(action="round",  name="post-quality")  # one round on demand
  BakeoffFactory(action="status", name="post-quality")
  BakeoffFactory(action="report", name="post-quality", window=15)
  BakeoffFactory(action="stop",   name="post-quality")
  BakeoffFactory(action="list")

Storage
=======

  ~/.rapp/bakeoffs/<name>/
      config.json          — task spec, variants, rubric
      lineage.json         — every round + mutation + score
      variants/<id>.json   — current system prompts (mutated over time)
      generations/N.json   — per-round artifact
      logs/loop.log        — keepalive logs
      pump.pid             — pump process id (when running)

LLM dispatch
============

Tries local RAPP brainstem (http://localhost:7071/chat) first — the
preferred path because it gives you control over model choice (Opus 4.7,
GPT-5, Claude Sonnet, etc.) via the brainstem's /models/set endpoint.
Falls back to Azure/OpenAI from env vars. Has retry+backoff baked in
so a single brainstem hiccup doesn't kill a round.

Portability
===========

This file is self-contained Python. Only deps: `agents.basic_agent`
(any RAPP brainstem ships it) and stdlib. Drop it into any brainstem's
agents/ directory; auto-discovery picks it up; the model gets a tool
called `BakeoffFactory` with the action set above.
"""
from __future__ import annotations

import json
import os
import pathlib
import random
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timezone
from statistics import mean

try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:                       # last-resort standalone
        def __init__(self, name, metadata):
            self.name, self.metadata = name, metadata


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/bakeoff_factory",
    "version": "0.1.2",
    "display_name": "BakeoffFactory",
    "description": (
        "Runs a persistent tournament where prompt variants compete on a text task, an LLM judge scores outputs, and the worst variant mutates toward the best."
    ),
    "author": "kody-w",
    "tags": ["meta", "evolution", "tournament", "loop", "self-improving",
             "composite", "rapplication"],
    "category": "pipeline",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {
        "args": {
            "action": "spawn",
            "name": "post-quality",
            "task_description": "Write one short, engaging social-media post.",
            "input_pool": ["productivity hacks", "AI agents", "weekend projects"],
            "variants": [
                {"id": "v1", "name": "concrete",
                 "system": "Open with a specific number or named thing. No abstractions."},
                {"id": "v2", "name": "voice",
                 "system": "Open with a strong opinion, defend it in one breath."},
            ],
            "rounds_per_mutation": 3,
        }
    },
}


# ─── Storage paths ──────────────────────────────────────────────────────────

ROOT = pathlib.Path(os.environ.get("RAPP_BAKEOFFS_ROOT",
                                   pathlib.Path.home() / ".rapp" / "bakeoffs"))


def _workspace(name: str) -> pathlib.Path:
    ws = ROOT / re.sub(r"[^a-zA-Z0-9._-]", "_", name)
    ws.mkdir(parents=True, exist_ok=True)
    (ws / "variants").mkdir(exist_ok=True)
    (ws / "generations").mkdir(exist_ok=True)
    (ws / "logs").mkdir(exist_ok=True)
    return ws


def _load_json(path: pathlib.Path, default):
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text())
    except (json.JSONDecodeError, OSError):
        return default


def _save_json(path: pathlib.Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2))
    tmp.replace(path)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


# ─── LLM dispatch — brainstem first, retry, then Azure/OpenAI fallback ──────

BRAIN_URL = os.environ.get("RAPP_BRAINSTEM_URL", "http://localhost:7071/chat")


def _llm_call(system: str, user: str, timeout: int = 120, retries: int = 3) -> str:
    """Call brainstem with retry+backoff; fall back to Azure/OpenAI."""
    for attempt in range(retries):
        try:
            body = json.dumps({
                "user_input": f"[SYSTEM]\n{system}\n[/SYSTEM]\n\n{user}",
                "system": system,
            }).encode("utf-8")
            req = urllib.request.Request(
                BRAIN_URL, data=body,
                headers={"Content-Type": "application/json"},
            )
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = json.loads(r.read())
            out = (data.get("response") or data.get("reply") or "").strip()
            if out and "no LLM configured" not in out:
                return out
        except (urllib.error.URLError, json.JSONDecodeError, TimeoutError):
            pass
        time.sleep(2 ** attempt)

    # Azure fallback
    messages = [{"role": "system", "content": system},
                {"role": "user", "content": user}]
    endpoint = os.environ.get("AZURE_OPENAI_ENDPOINT", "")
    api_key = os.environ.get("AZURE_OPENAI_API_KEY", "")
    deployment = (os.environ.get("AZURE_OPENAI_DEPLOYMENT")
                  or os.environ.get("AZURE_OPENAI_DEPLOYMENT_NAME", ""))
    if endpoint and api_key:
        url = endpoint
        if "/chat/completions" not in url:
            url = (url.rstrip("/") +
                   f"/openai/deployments/{deployment}/chat/completions"
                   f"?api-version=2025-01-01-preview")
        return _post(url, {"messages": messages, "model": deployment},
                     {"Content-Type": "application/json", "api-key": api_key})
    if os.environ.get("OPENAI_API_KEY"):
        return _post(
            "https://api.openai.com/v1/chat/completions",
            {"model": os.environ.get("OPENAI_MODEL", "gpt-4o"), "messages": messages},
            {"Content-Type": "application/json",
             "Authorization": "Bearer " + os.environ["OPENAI_API_KEY"]},
        )
    raise RuntimeError("The AI can't be reached. Start your Brainstem, sign in at http://localhost:7071, then ask again.")


def _post(url, body, headers):
    req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"),
                                 headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            j = json.loads(resp.read().decode("utf-8"))
        choices = j.get("choices") or []
        return (choices[0]["message"].get("content") or "") if choices else ""
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"The AI answered with an error (HTTP {e.code}: {e.read().decode('utf-8')[:200]}). Check your key, then ask again.")
    except urllib.error.URLError as e:
        raise RuntimeError(f"The AI can't be reached ({e}). Check your connection, then ask again.")


# ─── SOUL constants — the personas the loop calls ───────────────────────────

_SOUL_JUDGE = """You are a brutal but fair content judge. You score outputs on
a 0-10 rubric across the axes given to you. Return STRICT JSON only — no
markdown, no preamble.

Schema: {"<axis_1>": int, "<axis_2>": int, ..., "total": int,
         "verdict": "kill" | "keep" | "winner",
         "one_line_critique": str}

total = sum of axis scores. verdict = "kill" if total < (40% of max),
"winner" if total >= (75% of max), else "keep". Be honest. Generic AI-
voice prose is a 4, not a 6. Specific receipts beat eloquence."""


_SOUL_MUTATOR = """You evolve a content-generator's SYSTEM prompt to fix
specific failure modes — without losing its identity. You may cross-
pollinate: when shown a WINNER's prompt, lift ONE technique (a specific
clause, rule, or constraint) and graft it into the loser's prompt, keeping
the loser's identity intact.

Rising-tide principle: when the lowest-performing variant absorbs one
technique from the highest, the gap closes and the floor rises. Variants
stay distinct (different identities, different strategies); proven
techniques spread.

Rules:
- Change ONE thing. A targeted edit, not a rewrite.
- Preserve the variant's name and strategic identity.
- If a WINNER prompt is shown, lift exactly one technique from it.
- Length similar to the input.
- No commentary, no markdown, no preamble. Output ONLY the new SYSTEM body."""


_DEFAULT_CONTROL_SYSTEM = "You produce one short output for the user's task. Be concise. No preamble."


# ─── Bakeoff state helpers ──────────────────────────────────────────────────

def _config_path(ws: pathlib.Path) -> pathlib.Path:
    return ws / "config.json"


def _lineage_path(ws: pathlib.Path) -> pathlib.Path:
    return ws / "lineage.json"


def _variant_path(ws: pathlib.Path, vid: str) -> pathlib.Path:
    return ws / "variants" / f"{vid}.json"


def _load_variants(ws: pathlib.Path) -> dict:
    out = {}
    for path in sorted((ws / "variants").glob("*.json")):
        try:
            v = json.loads(path.read_text())
            out[v["id"]] = v
        except Exception:
            continue
    return out


def _judge_output(output: str, rubric_axes: list, max_per_axis: int = 10) -> dict:
    """Score an output via the judge persona. Returns normalized dict."""
    if not output or not output.strip():
        return {ax: 0 for ax in rubric_axes} | {
            "total": 0, "verdict": "kill",
            "one_line_critique": "empty output",
        }
    axes_text = ", ".join(rubric_axes)
    schema_keys = ", ".join(f'"{ax}": int' for ax in rubric_axes)
    judge_user = (
        f"Rubric axes (0-{max_per_axis} each): {axes_text}\n\n"
        f"Output to score:\n\n{output}\n\n"
        f"Return STRICT JSON: {{{schema_keys}, "
        f'"total": int, "verdict": "kill"|"keep"|"winner", '
        f'"one_line_critique": str}}'
    )
    try:
        raw = _llm_call(_SOUL_JUDGE, judge_user, timeout=90)
    except Exception as e:
        return {ax: 0 for ax in rubric_axes} | {
            "total": 0, "verdict": "kill",
            "one_line_critique": f"judge call failed: {e}",
        }
    s_idx = raw.find("{")
    e_idx = raw.rfind("}")
    if s_idx < 0 or e_idx <= s_idx:
        return {ax: 0 for ax in rubric_axes} | {
            "total": 0, "verdict": "kill",
            "one_line_critique": "judge returned non-JSON",
        }
    try:
        parsed = json.loads(raw[s_idx:e_idx + 1])
    except json.JSONDecodeError:
        return {ax: 0 for ax in rubric_axes} | {
            "total": 0, "verdict": "kill",
            "one_line_critique": "judge JSON parse failed",
        }
    max_total = max_per_axis * len(rubric_axes)
    for ax in rubric_axes:
        try:
            parsed[ax] = max(0, min(max_per_axis, int(parsed.get(ax, 0))))
        except (TypeError, ValueError):
            parsed[ax] = 0
    parsed["total"] = sum(parsed[ax] for ax in rubric_axes)
    if parsed["total"] >= int(0.75 * max_total):
        parsed["verdict"] = "winner"
    elif parsed["total"] < int(0.40 * max_total):
        parsed["verdict"] = "kill"
    else:
        parsed["verdict"] = parsed.get("verdict", "keep")
    parsed.setdefault("one_line_critique", "")
    return parsed


def _find_worst_variant(generations: list, rubric_axes: list) -> tuple:
    """Return (variant_id, [failing_axes]) for the worst non-control variant
    over the last 3 generations."""
    if len(generations) < 3:
        return None, []
    recent = generations[-3:]
    totals = defaultdict(list)
    fails = defaultdict(list)
    for g in recent:
        for vid, r in g.get("results", {}).items():
            if vid.startswith("control"):
                continue
            score = r.get("score") or {}
            totals[vid].append(score.get("total", 0))
            for ax in rubric_axes:
                if score.get(ax, 99) <= 4:
                    fails[vid].append(ax)
    if not totals:
        return None, []
    avgs = {vid: mean(t) for vid, t in totals.items()}
    worst = min(avgs, key=avgs.get)
    top_fails = [ax for ax, _ in Counter(fails.get(worst, [])).most_common(2)]
    return worst, top_fails


def _find_best_variant(generations: list, exclude: str | None = None) -> str | None:
    if len(generations) < 3:
        return None
    recent = generations[-3:]
    totals = defaultdict(list)
    for g in recent:
        for vid, r in g.get("results", {}).items():
            if vid.startswith("control") or vid == exclude:
                continue
            score = r.get("score") or {}
            totals[vid].append(score.get("total", 0))
    if not totals:
        return None
    avgs = {vid: mean(t) for vid, t in totals.items()}
    return max(avgs, key=avgs.get)


def _mutate_variant(ws: pathlib.Path, loser_id: str, winner_id: str | None,
                    failing_axes: list) -> dict:
    """Rewrite the loser's system via the mutator persona, with winner DNA."""
    loser_path = _variant_path(ws, loser_id)
    if not loser_path.exists():
        return {"ok": False, "error": "loser_missing"}
    loser = json.loads(loser_path.read_text())
    winner_clause = ""
    if winner_id:
        winner_path = _variant_path(ws, winner_id)
        if winner_path.exists():
            winner = json.loads(winner_path.read_text())
            winner_clause = (
                f"\n\nWINNER ('{winner_id}') SYSTEM — lift ONE technique:\n"
                f'"""\n{winner["system"]}\n"""'
            )
    ask = (
        f"Variant: {loser_id} ({loser.get('name', '')})\n"
        f"Failure axes: {', '.join(failing_axes) or 'general quality'}\n\n"
        f"CURRENT SYSTEM:\n\"\"\"\n{loser['system']}\n\"\"\"{winner_clause}\n\n"
        f"Rewrite the SYSTEM to address the failure axes. ONE targeted change.\n"
        f"If a WINNER is shown, graft exactly one of its techniques.\n"
        f"Output ONLY the new SYSTEM body."
    )
    try:
        new_body = _llm_call(_SOUL_MUTATOR, ask, timeout=120)
    except Exception as e:
        return {"ok": False, "error": f"llm: {e}"}
    new_body = new_body.strip().strip('"').strip("'").strip()
    if new_body.startswith("```"):
        new_body = new_body.split("\n", 1)[1] if "\n" in new_body else new_body
        new_body = new_body.rsplit("```", 1)[0].strip()
    if len(new_body) < 50 or len(new_body) > 6000:
        return {"ok": False, "error": "out_of_bounds_len"}
    loser["system"] = new_body
    loser["mutations"] = loser.get("mutations", 0) + 1
    loser.setdefault("history", []).append({
        "ts": _now(), "donor": winner_id,
        "failing_axes": failing_axes,
        "new_system_preview": new_body[:200],
    })
    _save_json(loser_path, loser)
    return {"ok": True, "donor": winner_id,
            "failing_axes": failing_axes,
            "new_system_preview": new_body[:200]}


def _run_one_round(ws: pathlib.Path, cfg: dict) -> dict:
    """Execute one bakeoff round. Returns the generation record."""
    variants = _load_variants(ws)
    if not variants:
        raise RuntimeError("no variants loaded")
    task_input = random.choice(cfg["input_pool"]) if cfg.get("input_pool") else ""
    task_template = cfg.get("task_template",
                            "Task: {task}\n\nInput: {input}\n\nProduce one output.")
    user_prompt = task_template.format(
        task=cfg["task_description"], input=task_input,
    )
    results = {}
    # Variants
    for vid, v in variants.items():
        try:
            out = _llm_call(v["system"], user_prompt, timeout=120)
            score = _judge_output(out, cfg["rubric_axes"])
            results[vid] = {
                "name": v.get("name", vid),
                "mutations": v.get("mutations", 0),
                "output": out,
                "score": score,
            }
        except Exception as e:
            results[vid] = {"error": str(e), "output": None, "score": None}
    # Control
    ctrl_system = cfg.get("control_system") or _DEFAULT_CONTROL_SYSTEM
    try:
        ctrl_out = _llm_call(ctrl_system, user_prompt, timeout=120)
        ctrl_score = _judge_output(ctrl_out, cfg["rubric_axes"])
        results["control"] = {"name": "control", "output": ctrl_out,
                              "score": ctrl_score, "mutations": 0}
    except Exception as e:
        results["control"] = {"error": str(e), "output": None, "score": None}

    return {
        "ts": _now(),
        "input": task_input,
        "results": results,
    }


# ─── The agent ──────────────────────────────────────────────────────────────

class BakeoffFactoryAgent(BasicAgent):

    def __init__(self):
        self.name = "BakeoffFactory"
        self.metadata = {
            "name": self.name,
            "description": (
                "Run a generic content-improvement bakeoff. Variants compete "
                "on a task; a judge scores every output on a rubric; the worst "
                "variant evolves by grafting techniques from the best.\n\n"
                "Actions:\n"
                " - spawn:  initialize a bakeoff with task + variants + rubric\n"
                " - round:  run one round on demand (returns scores)\n"
                " - report: render a meta-review of the last N rounds\n"
                " - status: snapshot of one bakeoff (rounds, mutations, gap)\n"
                " - stop:   halt the background pump for a bakeoff\n"
                " - list:   every bakeoff on this machine\n"
                " - pump:   start a background pump loop (forever)\n\n"
                "Storage lives under ~/.rapp/bakeoffs/<name>/. LLM dispatch "
                "tries the local brainstem first (so model choice is yours) "
                "and falls back to Azure/OpenAI."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string",
                               "enum": ["spawn", "round", "report",
                                        "status", "stop", "list", "pump"]},
                    "name": {"type": "string",
                             "description": "Bakeoff name (slug). Required for all but list."},
                    "task_description": {"type": "string",
                                         "description": "What every variant produces. Required for spawn."},
                    "input_pool": {"type": "array", "items": {"type": "string"},
                                   "description": "Inputs randomly sampled each round."},
                    "task_template": {"type": "string",
                                      "description": "Jinja-like {task}/{input} template. Optional."},
                    "variants": {"type": "array",
                                 "items": {"type": "object"},
                                 "description": "List of {id,name,system} for each competing strategy. Required for spawn."},
                    "rubric_axes": {"type": "array", "items": {"type": "string"},
                                    "description": "Axes the judge scores. Default: ['specificity','voice','hook','craft']."},
                    "control_system": {"type": "string",
                                       "description": "System prompt for the bare baseline control."},
                    "rounds_per_mutation": {"type": "integer",
                                            "description": "Mutate worst variant every N rounds. Default 3."},
                    "round_interval_s": {"type": "integer",
                                         "description": "Pump cadence in seconds. Default 240."},
                    "max_rounds": {"type": "integer",
                                   "description": "Stop after this many rounds (pump action). Default: forever."},
                    "window": {"type": "integer",
                               "description": "Report window. Default 15."},
                },
                "required": ["action"],
            },
        }
        super().__init__(self.name, self.metadata)

    # ── action: spawn ─────────────────────────────────────────────────────

    def _spawn(self, name=None, task_description=None, input_pool=None, variants=None,
               rubric_axes=None, control_system=None, rounds_per_mutation=None,
               round_interval_s=None, task_template=None, **_):
        if not name:
            return json.dumps({"status": "error", "message": "name required"})
        if not task_description:
            return json.dumps({"status": "error", "message": "task_description required"})
        if not variants or len(variants) < 2:
            return json.dumps({"status": "error",
                "message": "Provide at least 2 variants — bakeoff needs competitors."})

        ws = _workspace(name)
        cfg = {
            "name": name,
            "task_description": task_description,
            "input_pool": input_pool or [""],
            "task_template": task_template or "Task: {task}\n\nInput: {input}\n\nProduce one output.",
            "rubric_axes": rubric_axes or ["specificity", "voice", "hook", "craft"],
            "control_system": control_system,
            "rounds_per_mutation": int(rounds_per_mutation or 3),
            "round_interval_s": int(round_interval_s or 240),
            "created_at": _now(),
        }
        _save_json(_config_path(ws), cfg)
        # Variants
        for v in variants:
            vid = v.get("id") or re.sub(r"[^a-z0-9]+", "_", (v.get("name") or "v").lower())
            entry = {
                "id": vid,
                "name": v.get("name", vid),
                "system": v["system"],
                "mutations": 0,
                "born_at": _now(),
            }
            _save_json(_variant_path(ws, vid), entry)
        # Lineage seed
        _save_json(_lineage_path(ws), {
            "_meta": {"started_at": _now()},
            "generations": [], "mutations": [],
        })
        return json.dumps({
            "status": "ok", "action": "spawn", "name": name,
            "workspace": str(ws),
            "variants": [v["id"] if "id" in v
                         else re.sub(r"[^a-z0-9]+", "_", v["name"].lower())
                         for v in variants],
            "message": (
                f"Bakeoff '{name}' initialized at {ws}.\n"
                f"Call action='round' to run one round on demand, "
                f"or action='pump' to start the background loop."
            ),
        })

    # ── action: round ─────────────────────────────────────────────────────

    def _round(self, name, **_):
        if not name:
            return json.dumps({"status": "error", "message": "name required"})
        ws = _workspace(name)
        cfg = _load_json(_config_path(ws), None)
        if not cfg:
            return json.dumps({"status": "error",
                "message": f"bakeoff '{name}' not initialized. Call action='spawn' first."})
        lin = _load_json(_lineage_path(ws), {"generations": [], "mutations": []})
        record = _run_one_round(ws, cfg)
        if all(r.get("error") for r in record["results"].values()):
            return json.dumps({"status": "error", "action": "round", "name": name,
                               "message": record["results"]["control"]["error"]})
        gen_num = len(lin["generations"]) + 1
        record["gen"] = gen_num
        lin["generations"].append(record)
        # Persist per-round file too
        _save_json(ws / "generations" / f"{gen_num:04d}.json", record)
        # Maybe mutate
        rpm = cfg.get("rounds_per_mutation", 3)
        mutation = None
        if gen_num >= rpm and gen_num % rpm == 0:
            worst, fails = _find_worst_variant(lin["generations"], cfg["rubric_axes"])
            winner = _find_best_variant(lin["generations"], exclude=worst) if worst else None
            if worst:
                mutation = _mutate_variant(ws, worst, winner, fails)
                mutation.update({"gen": gen_num, "variant_id": worst,
                                 "ts": _now()})
                lin["mutations"].append(mutation)
        _save_json(_lineage_path(ws), lin)
        scores = {vid: (r.get("score") or {}).get("total", "ERR")
                  for vid, r in record["results"].items()}
        return json.dumps({
            "status": "ok", "action": "round", "name": name,
            "gen": gen_num,
            "scores": scores,
            "mutation": mutation,
        })

    # ── action: report ────────────────────────────────────────────────────

    def _report(self, name, window=15, **_):
        if not name:
            return json.dumps({"status": "error", "message": "name required"})
        ws = _workspace(name)
        lin = _load_json(_lineage_path(ws), None)
        cfg = _load_json(_config_path(ws), None)
        if not lin or not cfg:
            return json.dumps({"status": "error",
                "message": f"bakeoff '{name}' not initialized."})
        gens = lin.get("generations", [])
        if not gens:
            return json.dumps({"status": "ok", "name": name,
                "message": "no generations yet"})
        win = int(window or 15)
        recent = gens[-win:]
        vtotals = defaultdict(list)
        vaxes = defaultdict(lambda: defaultdict(list))
        for g in recent:
            for vid, r in g.get("results", {}).items():
                s = r.get("score") or {}
                t = s.get("total")
                if t is None:
                    continue
                vtotals[vid].append(t)
                for ax in cfg["rubric_axes"]:
                    vaxes[vid][ax].append(s.get(ax, 0))
        rows = sorted(((vid, mean(ts), len(ts))
                       for vid, ts in vtotals.items()),
                      key=lambda r: -r[1])
        all_avgs = [r[1] for r in rows]
        report = {
            "name": name,
            "total_generations": len(gens),
            "window": len(recent),
            "tally": [{"variant": vid, "avg": round(a, 2), "n": n,
                       "axes": {ax: round(mean(vaxes[vid][ax]), 1)
                                for ax in cfg["rubric_axes"]}}
                      for vid, a, n in rows],
            "floor": round(min(all_avgs), 2) if all_avgs else None,
            "ceiling": round(max(all_avgs), 2) if all_avgs else None,
            "gap": round(max(all_avgs) - min(all_avgs), 2) if all_avgs else None,
            "mutations_total": len(lin.get("mutations", [])),
            "recent_mutations": lin.get("mutations", [])[-3:],
        }
        return json.dumps({"status": "ok", "action": "report", **report},
                          indent=2)

    # ── action: status ────────────────────────────────────────────────────

    def _status(self, name, **_):
        if not name:
            return json.dumps({"status": "error", "message": "name required"})
        ws = _workspace(name)
        cfg = _load_json(_config_path(ws), None)
        lin = _load_json(_lineage_path(ws), None)
        if not cfg:
            return json.dumps({"status": "error",
                "message": f"bakeoff '{name}' not initialized."})
        pid_file = ws / "pump.pid"
        pump_alive = False
        if pid_file.exists():
            try:
                pid = int(pid_file.read_text().strip())
                os.kill(pid, 0)
                pump_alive = True
            except (ProcessLookupError, ValueError, PermissionError):
                pump_alive = False
        return json.dumps({
            "status": "ok", "action": "status",
            "name": name,
            "workspace": str(ws),
            "rounds": len((lin or {}).get("generations", [])),
            "mutations": len((lin or {}).get("mutations", [])),
            "pump_alive": pump_alive,
            "variants": list(_load_variants(ws).keys()),
            "config_summary": {
                "task": cfg.get("task_description", "")[:100],
                "rubric": cfg.get("rubric_axes"),
                "input_pool_size": len(cfg.get("input_pool", [])),
                "round_interval_s": cfg.get("round_interval_s"),
            },
        }, indent=2)

    # ── action: list ──────────────────────────────────────────────────────

    def _list(self, **_):
        ROOT.mkdir(parents=True, exist_ok=True)
        out = []
        for d in sorted(ROOT.iterdir()) if ROOT.exists() else []:
            if not d.is_dir():
                continue
            cfg = _load_json(_config_path(d), None)
            lin = _load_json(_lineage_path(d), None)
            if not cfg:
                continue
            out.append({
                "name": d.name,
                "rounds": len((lin or {}).get("generations", [])),
                "mutations": len((lin or {}).get("mutations", [])),
                "task": cfg.get("task_description", "")[:80],
                "workspace": str(d),
            })
        return json.dumps({"status": "ok", "action": "list",
                           "bakeoffs": out, "count": len(out)}, indent=2)

    # ── action: stop ──────────────────────────────────────────────────────

    def _stop(self, name, **_):
        if not name:
            return json.dumps({"status": "error", "message": "name required"})
        ws = _workspace(name)
        pid_file = ws / "pump.pid"
        if not pid_file.exists():
            return json.dumps({"status": "ok", "action": "stop",
                "message": f"no pump running for '{name}'."})
        try:
            pid = int(pid_file.read_text().strip())
            os.kill(pid, 15)
            pid_file.unlink(missing_ok=True)
            return json.dumps({"status": "ok", "action": "stop",
                               "pid": pid, "name": name})
        except (ProcessLookupError, ValueError) as e:
            pid_file.unlink(missing_ok=True)
            return json.dumps({"status": "ok", "action": "stop",
                "message": f"pid already gone: {e}"})

    # ── action: pump (start background loop) ──────────────────────────────

    def _pump(self, name, max_rounds=None, **_):
        if not name:
            return json.dumps({"status": "error", "message": "name required"})
        ws = _workspace(name)
        cfg = _load_json(_config_path(ws), None)
        if not cfg:
            return json.dumps({"status": "error",
                "message": f"bakeoff '{name}' not initialized."})
        pid_file = ws / "pump.pid"
        if pid_file.exists():
            try:
                existing = int(pid_file.read_text().strip())
                os.kill(existing, 0)
                return json.dumps({"status": "ok", "action": "pump",
                    "message": f"pump already running for '{name}' (pid {existing}).",
                    "pid": existing})
            except (ProcessLookupError, ValueError, PermissionError):
                pid_file.unlink(missing_ok=True)
        # Spawn a child python that loops calling _round
        runner_code = (
            "import os, time, sys, json, datetime, urllib.request\n"
            f"from pathlib import Path\n"
            f"sys.path.insert(0, '{os.path.dirname(os.path.abspath(__file__))}')\n"
            f"import importlib; bf = importlib.import_module({pathlib.Path(__file__).stem!r})\n"  # whatever name this file was saved under
            f"name = {json.dumps(name)}\n"
            f"max_rounds = {repr(max_rounds)}\n"
            "agent = bf.BakeoffFactoryAgent()\n"
            "ws = bf._workspace(name)\n"
            "cfg = bf._load_json(bf._config_path(ws), {})\n"
            "(ws/'pump.pid').write_text(str(os.getpid()))\n"
            "(ws/'logs').mkdir(exist_ok=True)\n"
            "rounds = 0\n"
            "log = open(ws/'logs'/'pump.log', 'a')\n"
            "while True:\n"
            "    try:\n"
            "        r = agent._round(name=name)\n"
            "        log.write(f'[{datetime.datetime.utcnow().isoformat()}Z] {r}\\n')\n"
            "        log.flush()\n"
            "    except Exception as e:\n"
            "        log.write(f'ERR {e}\\n')\n"
            "        log.flush()\n"
            "    rounds += 1\n"
            "    if max_rounds is not None and rounds >= max_rounds:\n"
            "        break\n"
            "    time.sleep(cfg.get('round_interval_s', 240))\n"
            "log.close()\n"
            "(ws/'pump.pid').unlink(missing_ok=True)\n"
        )
        runner_path = ws / "_pump_runner.py"
        runner_path.write_text(runner_code)
        proc = subprocess.Popen(
            [sys.executable, str(runner_path)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        return json.dumps({
            "status": "ok", "action": "pump", "name": name,
            "pid": proc.pid,
            "interval_s": cfg.get("round_interval_s", 240),
            "max_rounds": max_rounds,
            "message": (
                f"Pump started for '{name}' (pid {proc.pid}). "
                f"Tail logs at {ws/'logs'/'pump.log'}. "
                f"Stop with action='stop'."
            ),
        })

    # ── dispatch ──────────────────────────────────────────────────────────

    def perform(self, action="list", **kwargs):
        try:
            if action == "spawn":
                return self._spawn(**kwargs)
            if action == "round":
                return self._round(**kwargs)
            if action == "report":
                return self._report(**kwargs)
            if action == "status":
                return self._status(**kwargs)
            if action == "list":
                return self._list(**kwargs)
            if action == "stop":
                return self._stop(**kwargs)
            if action == "pump":
                return self._pump(**kwargs)
            return json.dumps({"status": "error",
                "message": f"unknown action '{action}'."})
        except Exception as e:
            return json.dumps({"status": "error", "exception": str(e)})
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
