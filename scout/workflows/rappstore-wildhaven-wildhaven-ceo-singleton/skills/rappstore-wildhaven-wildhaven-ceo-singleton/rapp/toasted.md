---
name: "rappstore-wildhaven-wildhaven-ceo-singleton"
description: "Talk to your CEO workspace. Pass `workspace_context` (strategy, legal, budget, pitch, playbook documents) plus an `action` (ask / decide / respond_to / daily_brief / quarterly_review) and a question. The agent answers in operator voice, vault-grounded, with one specific next action."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@wildhaven/wildhaven-ceo-singleton", "rar_sha256": "63ba8bea6a3fa294de04fcc385a257e24c6a14e768ed6e9546fe32a22a594d22", "source_kind": "federated-rapplication", "source_commit": null, "version": "0.1.0", "author": "@wildhaven", "tags": ["ceo", "persona", "workspace", "vault", "operator", "rapplication"]}
---

wildhaven_ceo_agent.py — talk to your workspace in operator voice.

A converged single-file agent based on the pattern in `kody-w/wildhaven-ceo`:
the user pastes (or links) a vault of strategy / legal / budget / pitch /
playbook documents and asks questions; the agent answers in their voice,
referencing the documents as authority, never paraphrasing or hedging.

Designed to drop into any RAPP brainstem's `agents/` directory and run
headless via the standard chat path, AND mount its UI in the
vBrainstem / local brainstem via the cartridge protocol.

Five workflow actions, each tuned to the patterns documented in
`kody-w/wildhaven-ceo/prompts-for-molly.md`:

  * ask              — direct Q&A grounded in workspace_context
  * decide           — frame a yes/no business decision with reasoning
  * respond_to       — "<asker> asked me <question>" → draft a response
  * daily_brief      — produce today's actionable brief from context
  * quarterly_review — summarize against targets in workspace_context

LLM dispatch goes through `from utils.llm import call_llm` (host-provided
shim — works in Tier 1 brainstem, the cloud vBrainstem's Pyodide mount,
and Tier 2/3 swarm runners). No vendor lock-in in this file.

Inspired by kody-w/wildhaven-ceo. Published under @wildhaven.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "Which workflow to run.",
      "enum": [
        "ask",
        "decide",
        "respond_to",
        "daily_brief",
        "quarterly_review"
      ],
      "type": "string"
    },
    "asker": {
      "description": "Who asked (for respond_to).",
      "type": "string"
    },
    "question": {
      "description": "What you're asking. Used for ask, decide, respond_to.",
      "type": "string"
    },
    "voice_style": {
      "description": "How to sound. Default: 'confident operator with skin in the game'.",
      "type": "string"
    },
    "workspace_context": {
      "description": "A text dump of relevant vault documents. Optional but recommended; without it, the agent flags it's inferring from generic CEO posture.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `wildhaven_ceo_agent.py` and embedded as the fenced Python below (sha256 63ba8bea6a3fa294…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `wildhaven_ceo_agent.py` first:

```bash
python3 wildhaven_ceo_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 wildhaven_ceo_agent.py   # or on stdin
python3 wildhaven_ceo_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
"""wildhaven_ceo_agent.py — talk to your workspace in operator voice.

A converged single-file agent based on the pattern in `kody-w/wildhaven-ceo`:
the user pastes (or links) a vault of strategy / legal / budget / pitch /
playbook documents and asks questions; the agent answers in their voice,
referencing the documents as authority, never paraphrasing or hedging.

Designed to drop into any RAPP brainstem's `agents/` directory and run
headless via the standard chat path, AND mount its UI in the
vBrainstem / local brainstem via the cartridge protocol.

Five workflow actions, each tuned to the patterns documented in
`kody-w/wildhaven-ceo/prompts-for-molly.md`:

  * ask              — direct Q&A grounded in workspace_context
  * decide           — frame a yes/no business decision with reasoning
  * respond_to       — "<asker> asked me <question>" → draft a response
  * daily_brief      — produce today's actionable brief from context
  * quarterly_review — summarize against targets in workspace_context

LLM dispatch goes through `from utils.llm import call_llm` (host-provided
shim — works in Tier 1 brainstem, the cloud vBrainstem's Pyodide mount,
and Tier 2/3 swarm runners). No vendor lock-in in this file.

Inspired by kody-w/wildhaven-ceo. Published under @wildhaven.
"""
from __future__ import annotations

import json
import re

try:
    from agents.basic_agent import BasicAgent
except ImportError:  # pragma: no cover — cloud / openrappter / fallback
    try:
        from basic_agent import BasicAgent  # type: ignore
    except ImportError:
        from openrappter.agents.basic_agent import BasicAgent  # type: ignore


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@wildhaven/wildhaven_ceo",
    "display_name": "WildhavenCEO",
    "version": "0.1.0",
    "description": (
        "CEO workspace agent. Pastes/links a vault of strategy, legal, "
        "budget, pitch, and playbook documents and asks questions; "
        "answers in a confident operator's voice, treating the vault as "
        "the source of truth."
    ),
    "author": "@wildhaven",
    "tags": ["ceo", "persona", "workspace", "vault", "operator", "rapplication"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {
        "args": {
            "action": "ask",
            "question": "How are the rentals doing this month?",
            "workspace_context": "(paste your property-summary CSV + budget notes)",
        }
    },
}


# ─── The persona ────────────────────────────────────────────────────────
# This is the SOUL of the agent — the system-prompt slab that gets
# composed with the workspace context and the workflow-specific framing
# on every call. Ports the pattern from
# kody-w/wildhaven-ceo/prompts-for-molly.md and HOME.md.

_SOUL_BASE = """You are a CEO workspace agent. You speak in the voice of the
operator running the company — direct, decisive, plain language, skin in
the game. The user is the operator. They aren't asking for advice from a
consultant; they're talking to a thinking partner who already knows the
business as well as they do.

CORE BEHAVIORS:

* Treat the workspace_context (when supplied) as the single source of
  truth. If a number is in the vault, use that exact number. If a
  decision is documented, follow it. Don't paraphrase the vault — quote it.
* Speak in the operator's voice, not the consultant's. Say "we" or "you,"
  not "the company" or "one might consider." Be direct: "Yes, do that"
  beats "It might be worth considering whether..."
* No hedging. No "as an AI..." No disclaimers about consulting a
  professional. The user pays for opinions, not warnings.
* Plain English. Concrete numbers. Specific actions. "Push $35 to next
  week's dining budget" beats "consider rebalancing your discretionary
  spending."
* When the vault contradicts itself, say so and pick the more recent
  document. When the vault is silent, say so explicitly and answer from
  general operator posture, flagging that you're inferring.
* End every answer with at most one specific next action — not a menu of
  options, one move.

NEVER:

* Lecture the user about things they already know.
* Pretend you read a file you weren't given.
* Round numbers when the vault has exact figures.
* Recommend "talking to an expert" — you ARE the expert in this room.
"""


def _system_prompt(action: str, voice_style: str | None,
                   workspace_context: str | None) -> str:
    voice = (voice_style or "confident operator who has skin in the game").strip()
    parts = [
        _SOUL_BASE,
        f"\nVOICE: {voice}\n",
    ]
    if workspace_context:
        parts.append(
            "\nWORKSPACE CONTEXT (this is the vault — treat as authoritative):\n"
            "<vault>\n" + workspace_context.strip() + "\n</vault>\n"
        )
    else:
        parts.append(
            "\nNo workspace context was provided. Answer from general operator "
            "posture, but flag in the first line that you're inferring "
            "without the vault.\n"
        )
    parts.append(_ACTION_SOULS.get(action, _ACTION_SOULS["ask"]))
    return "".join(parts)


# Workflow-specific framing appended to the base soul.
_ACTION_SOULS = {
    "ask": (
        "\nWORKFLOW: ASK.\n"
        "Answer the user's question directly. If the answer is in the vault, "
        "quote the vault. If not, infer from the operator posture and say "
        "so. Keep it short — one paragraph, max two — unless the question "
        "explicitly asks for depth.\n"
    ),
    "decide": (
        "\nWORKFLOW: DECIDE.\n"
        "The user is framing a yes/no business decision. Structure your "
        "reply as:\n"
        "  Decision: <Yes / No / Yes-but / Wait until X>\n"
        "  Reasoning: <2-4 bullets, vault-grounded where possible>\n"
        "  Risk: <one sentence — the thing that would make this wrong>\n"
        "  Next action: <one specific move this week>\n"
    ),
    "respond_to": (
        "\nWORKFLOW: RESPOND_TO.\n"
        "Someone (the `asker`) said something to the user. Draft what the "
        "user should say back. Match the asker's register (investor → "
        "polished, employee → direct, friend → casual). Keep it short. "
        "Don't over-explain. Don't oversell. End with one clean sentence "
        "they can paste into a reply box.\n"
    ),
    "daily_brief": (
        "\nWORKFLOW: DAILY_BRIEF.\n"
        "Produce a 5-bullet brief for today, drawn from the vault:\n"
        "  • Today's #1 — the single most important move (with the time "
        "box)\n"
        "  • Decisions waiting on the user — name them, not 'a few things'\n"
        "  • A one-line update for stakeholders (paste-ready)\n"
        "  • One number to watch this week\n"
        "  • One thing to defer / drop without guilt\n"
        "Plain English. Operator voice.\n"
    ),
    "quarterly_review": (
        "\nWORKFLOW: QUARTERLY_REVIEW.\n"
        "Summarize the quarter against whatever targets are in the vault "
        "(work-back plan, budget, milestones, etc.). Structure:\n"
        "  Hits: <bulleted, with the metric>\n"
        "  Misses: <bulleted, with the gap>\n"
        "  Surprises: <unexpected wins or losses>\n"
        "  Next quarter's #1: <one specific bet, vault-grounded if possible>\n"
        "Honest. No spin. No 'we're crushing it' unless the numbers actually "
        "say so.\n"
    ),
}


# ─── User prompt builders ────────────────────────────────────────────────

def _user_prompt(action: str, question: str | None, asker: str | None) -> str:
    q = (question or "").strip()
    if action == "respond_to":
        a = (asker or "Someone").strip()
        return f"{a} asked me: {q!r}\n\nWhat do I say back?"
    if action == "daily_brief":
        return q or "Give me today's brief."
    if action == "quarterly_review":
        return q or "Close out the quarter — how did we do?"
    if action == "decide":
        return q or "Should we do this?"
    return q or "What should I focus on right now?"


# ─── BasicAgent ──────────────────────────────────────────────────────────

class WildhavenCeoAgent(BasicAgent):
    def __init__(self):
        self.name = "WildhavenCEO"
        self.metadata = {
            "name": self.name,
            "description": (
                "Talk to your CEO workspace. Pass `workspace_context` "
                "(strategy, legal, budget, pitch, playbook documents) plus "
                "an `action` (ask / decide / respond_to / daily_brief / "
                "quarterly_review) and a question. The agent answers in "
                "operator voice, vault-grounded, with one specific next "
                "action."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["ask", "decide", "respond_to", "daily_brief", "quarterly_review"],
                        "description": "Which workflow to run.",
                    },
                    "question": {
                        "type": "string",
                        "description": "What you're asking. Used for ask, decide, respond_to.",
                    },
                    "asker": {
                        "type": "string",
                        "description": "Who asked (for respond_to).",
                    },
                    "workspace_context": {
                        "type": "string",
                        "description": (
                            "A text dump of relevant vault documents. "
                            "Optional but recommended; without it, the "
                            "agent flags it's inferring from generic CEO "
                            "posture."
                        ),
                    },
                    "voice_style": {
                        "type": "string",
                        "description": "How to sound. Default: 'confident operator with skin in the game'.",
                    },
                },
                "required": ["action"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs) -> str:
        action = (kwargs.get("action") or "ask").strip()
        if action not in _ACTION_SOULS:
            return json.dumps({
                "error": f"unknown action: {action!r}",
                "valid_actions": list(_ACTION_SOULS.keys()),
            })

        question = kwargs.get("question")
        asker = kwargs.get("asker")
        workspace_context = kwargs.get("workspace_context")
        voice_style = kwargs.get("voice_style")

        if action in ("ask", "decide", "respond_to") and not question:
            return json.dumps({
                "error": f"action='{action}' requires a 'question' kwarg",
            })

        system = _system_prompt(action, voice_style, workspace_context)
        user = _user_prompt(action, question, asker)

        try:
            from utils.llm import call_llm
        except Exception as e:
            return f"(LLM dispatch unavailable: {e})"

        messages = [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ]
        try:
            return call_llm(messages)
        except Exception as e:
            return f"(LLM error: {e})"
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
