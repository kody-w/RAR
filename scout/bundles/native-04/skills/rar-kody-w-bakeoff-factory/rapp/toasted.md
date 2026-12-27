---
name: "rar-kody-w-bakeoff-factory"
description: "Run a generic content-improvement bakeoff. Variants compete on a task; a judge scores every output on a rubric; the worst variant evolves by grafting techniques from the best.\n\nActions:\n - spawn:  initialize a bakeoff with task + variants + rubric\n - round:  run one round on demand (returns scores)\n - report: render a meta-review of the last N rounds\n - status: snapshot of one bakeoff (rounds, mutations, gap)\n - stop:   halt the background pump for a bakeoff\n - list:   every bakeoff on this machine\n - pump:   start a background pump loop (forever)\n\nStorage lives under ~/.rapp/bakeoffs/<name>/. LLM dispatch tries the local brainstem first (so model choice is yours) and falls back to Azure/OpenAI."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/bakeoff_factory", "rar_sha256": "349e5825b38a2c62fe59957246c161473b559f4da50aeebc45f8975369f5039d", "source_kind": "rar-agent", "source_commit": "d30a55478ef6158b33f25ec2b01504b76fb0bbab", "version": "0.1.2", "author": "kody-w", "tags": ["meta", "evolution", "tournament", "loop", "self-improving", "composite", "rapplication"]}
---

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
