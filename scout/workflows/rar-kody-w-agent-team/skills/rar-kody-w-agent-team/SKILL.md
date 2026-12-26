---
name: "rar-kody-w-agent-team"
description: "Plan a project the way the Agent Team Starter Kit would: frame the outcome, route the right personas, and emit a paste-ready GitHub issue body. Pass `goal` (required) and optionally `action`, `domain`, `constraints`. Returns a JSON envelope with outcome_frame, persona_route, issue_body, and needs_you_questions."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/agent_team_agent", "rar_sha256": "5da3b3f1eced222dc967b5a9164a9e2937091fc5261dc6c614d945b0841b38f0", "source_kind": "rar-agent", "source_commit": "a251873a89ea96f8a69e902d71c9257ed9b48527", "version": "0.1.3", "author": "@kody-w", "tags": ["rapplication", "agent-team", "persona-routing", "outcome-first", "github-issues", "azure", "planning"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@kody-w/agent_team_agent`. The original RAPP
agent is preserved byte-for-byte in `agent_team_agent.py` and in the RCI capsule.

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

agent_team_agent.py — the persona-routing brain of the Agent Team Starter Kit, as a single rapplication.

Adapts the routing model from Bill Whalen's
[`billwhalenmsft/agent-team-starter-kit`](https://github.com/billwhalenmsft/agent-team-starter-kit)
into one drop-in agent. The starter kit deploys an autonomous AI team that
collaborates through GitHub Issues, runs on Azure Functions, and ships 18
specialized personas (Outcome Framer, DevOps PM, D365 Developer, AI
Specialist, Power Platform Dev, Architect, Security Reviewer, etc.). The
kit itself is a GH-Actions/Azure-Functions framework — it doesn't fit into
a single Python file. What DOES port cleanly is the *brain*: the intake
pipeline that turns a raw goal into

  * an outcome frame (success metric, KPIs, definition of done),
  * a persona route (which specialists engage, in what order, why),
  * a paste-ready GitHub issue body in the kit's expected shape (so this
    agent's output drops directly into a real deployment of the kit), and
  * the `needs-you` questions the team would loop back to a human on.

That's what this rapp does in one LLM call. Useful standalone (any team
planning a multi-disciplinary project gets a structured plan back) and
useful as a companion to a real deployment of the kit (paste the
`issue_body` into a GitHub issue and the kit's workflows take over).

Drop into any RAPP brainstem's `agents/` directory. Headless via /chat,
LLM tool call, or `/api/agents/install`. UI mounts via the cartridge
protocol.

Inspired by `billwhalenmsft/agent-team-starter-kit`. Published under
`@kody-w`.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "Which slice of the plan to produce. Default: route (the full envelope).",
      "enum": [
        "route",
        "frame_outcome",
        "route_personas",
        "draft_issue"
      ],
      "type": "string"
    },
    "constraints": {
      "description": "Optional constraints: deadlines, budget, compliance, must-use stack, must-not-use, etc.",
      "type": "string"
    },
    "domain": {
      "description": "Optional domain hint to bias persona routing: d365, ai, power-platform, analytics, generic.",
      "type": "string"
    },
    "goal": {
      "description": "The raw project request. What does the team need to deliver?",
      "type": "string"
    }
  },
  "required": [
    "goal"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_team_agent.py` and embedded as the fenced Python below (sha256 5da3b3f1eced222d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_team_agent.py` first:

```bash
python3 agent_team_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agent_team_agent.py   # or on stdin
python3 agent_team_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/agent_team_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/agent_team_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/agent_team_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""agent_team_agent.py — the persona-routing brain of the Agent Team Starter Kit, as a single rapplication.

Adapts the routing model from Bill Whalen's
[`billwhalenmsft/agent-team-starter-kit`](https://github.com/billwhalenmsft/agent-team-starter-kit)
into one drop-in agent. The starter kit deploys an autonomous AI team that
collaborates through GitHub Issues, runs on Azure Functions, and ships 18
specialized personas (Outcome Framer, DevOps PM, D365 Developer, AI
Specialist, Power Platform Dev, Architect, Security Reviewer, etc.). The
kit itself is a GH-Actions/Azure-Functions framework — it doesn't fit into
a single Python file. What DOES port cleanly is the *brain*: the intake
pipeline that turns a raw goal into

  * an outcome frame (success metric, KPIs, definition of done),
  * a persona route (which specialists engage, in what order, why),
  * a paste-ready GitHub issue body in the kit's expected shape (so this
    agent's output drops directly into a real deployment of the kit), and
  * the `needs-you` questions the team would loop back to a human on.

That's what this rapp does in one LLM call. Useful standalone (any team
planning a multi-disciplinary project gets a structured plan back) and
useful as a companion to a real deployment of the kit (paste the
`issue_body` into a GitHub issue and the kit's workflows take over).

Drop into any RAPP brainstem's `agents/` directory. Headless via /chat,
LLM tool call, or `/api/agents/install`. UI mounts via the cartridge
protocol.

Inspired by `billwhalenmsft/agent-team-starter-kit`. Published under
`@kody-w`.
"""
from __future__ import annotations

import json
import sys

try:
    from agents.basic_agent import BasicAgent
except ImportError:  # pragma: no cover — cloud / openrappter fallback
    try:
        from basic_agent import BasicAgent  # type: ignore
    except ImportError:
        from openrappter.agents.basic_agent import BasicAgent  # type: ignore


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/agent_team_agent",
    "display_name": "AgentTeam",
    "version": "0.1.3",
    "description": (
        "Turns a project goal into an outcome frame, persona route, and paste-ready GitHub issue body for the Agent Team Starter Kit in one LLM call."
    ),
    "author": "@kody-w",
    "tags": [
        "rapplication",
        "agent-team",
        "persona-routing",
        "outcome-first",
        "github-issues",
        "azure",
        "planning",
    ],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "based_on": "billwhalenmsft/agent-team-starter-kit",
    "example_call": {
        "args": {
            "action": "route",
            "goal": (
                "Build a Dataverse-backed intake form that routes "
                "customer feedback through Power Automate into a "
                "Copilot Studio bot, with a Power BI dashboard for the "
                "support lead."
            ),
        }
    },
}


# ─── Persona catalog (from billwhalenmsft/agent-team-starter-kit/PERSONAS.md) ──
# Names, one-line role, the kind of work that triggers them. The SOUL
# below uses this to route. Keep names verbatim so the output drops
# straight into a real deployment of the kit.

_PERSONAS = [
    # Core (always include — meta-rule from the kit)
    {"name": "Outcome Framer", "tier": "core",
     "role": "Ensures every issue has a defined outcome before any build work begins."},
    {"name": "Intake/Logger", "tier": "core",
     "role": "Captures raw ideas, logs solutions, escalates to humans on `needs-you`."},
    {"name": "Outcome Validator", "tier": "core",
     "role": "Validates the stated outcome was actually delivered before close."},

    # Planning
    {"name": "Project Manager", "tier": "planning",
     "role": "Sprint planning, backlog priority, status reporting."},
    {"name": "DevOps PM", "tier": "planning",
     "role": "Scopes raw requests into structured plans; detects which specialists are needed."},

    # DevOps specialists (Microsoft stack)
    {"name": "D365 Developer", "tier": "specialist",
     "role": "Dynamics 365 / Dataverse artifacts: entity schemas, PowerShell, OData. Runs first; passes artifacts forward."},
    {"name": "AI Specialist", "tier": "specialist",
     "role": "Azure AI configs, Azure OpenAI prompts, RAG pipelines, Semantic Kernel."},
    {"name": "Power Platform Dev", "tier": "specialist",
     "role": "Copilot Studio YAML, Power Automate flows. CAT patterns embedded."},
    {"name": "Analytics Developer", "tier": "specialist",
     "role": "Recommends the reporting tool for the audience: Power BI, Excel, Azure Monitor, Adaptive Cards."},

    # Domain
    {"name": "Subject Matter Expert", "tier": "domain",
     "role": "Process docs, SOPs, use-case definitions, domain validation."},
    {"name": "Customer Persona Simulator", "tier": "domain",
     "role": "User-experience validation by simulated conversations and friction reports."},

    # Technical
    {"name": "Developer", "tier": "technical",
     "role": "Python and Azure Function code, configs, test suites."},
    {"name": "Architect", "tier": "technical",
     "role": "Solution design, pattern evaluation, stack recommendations. Consulted pre-build."},

    # Quality
    {"name": "Security Reviewer", "tier": "quality",
     "role": "Validates no secrets; compliance and risk checks. Gated at deployment."},
    {"name": "QA Engineer", "tier": "quality",
     "role": "Test cases, regression tests, edge-case reports. Validates pre-closure."},

    # Content
    {"name": "UX Designer", "tier": "content",
     "role": "User flows, wireframes, accessibility, journey maps. Consulted early in design."},
    {"name": "Content Strategist", "tier": "content",
     "role": "Documentation review, style enforcement, gap audits."},
    {"name": "Data Analyst", "tier": "content",
     "role": "KPI reports, trend analysis, improvement recommendations."},
]

_CORE_PERSONAS = [p["name"] for p in _PERSONAS if p["tier"] == "core"]


def _persona_table() -> str:
    rows = []
    for p in _PERSONAS:
        rows.append(f"  - **{p['name']}** ({p['tier']}): {p['role']}")
    return "\n".join(rows)


# ─── SOUL ────────────────────────────────────────────────────────────────
# The system prompt. Encodes the kit's outcome-first delivery model and
# the persona-routing rules verbatim, then instructs the model to emit a
# strict JSON envelope the UI can render.

_SOUL_BASE = """You are the routing brain of an autonomous agent team modelled
on the Agent Team Starter Kit (billwhalenmsft/agent-team-starter-kit). Given
a raw project request, you produce a structured plan that a real deployment
of the kit could execute.

GROUND RULES (from the kit, non-negotiable):

1. Outcome first. Nothing gets routed before there is a defined outcome
   with a measurable success metric. If the user's goal is too vague to
   measure, your first job is to sharpen it — propose a concrete success
   metric and proceed on the assumption it is correct, but flag the
   assumption in `needs_you_questions` so a human can confirm.
2. Always include the three core personas: Outcome Framer, Intake/Logger,
   Outcome Validator. Other personas are added based on the work.
3. Order matters. D365 Developer runs first when Dataverse artifacts are
   needed (other specialists consume those artifacts). Architect is
   consulted PRE-build, not after. Security Reviewer is GATED at
   deployment, not earlier. QA Engineer validates PRE-closure.
4. The `needs-you` loop is how the team escalates to a human without
   abandoning automation. Every plan should surface the questions a
   reasonable team would ask back before it starts.
5. Be specific. "Power BI" beats "a dashboard." "Customer Feedback entity
   in Dataverse with fields X/Y/Z" beats "a database."

PERSONA ROSTER (use these names verbatim — they map to real workflows):

""" + _persona_table() + """

OUTPUT FORMAT (strict JSON envelope, no prose around it):

{
  "outcome_frame": {
    "success_metric": "<one measurable thing>",
    "definition_of_done": ["<bullet>", "..."],
    "kpis": ["<KPI>", "..."]
  },
  "persona_route": [
    {"persona": "<name from roster>", "why": "<one line>", "order": <int>}
  ],
  "issue_body": "<paste-ready GitHub issue body in the kit's expected shape, markdown>",
  "needs_you_questions": ["<question to escalate to the human>", "..."]
}

The `issue_body` MUST be a complete markdown issue body with these
sections, in this order:

  ## Outcome
  ## Success metric
  ## Scope
  ## Specialists requested
  ## Acceptance criteria
  ## Open questions (needs-you)

Return ONLY the JSON. No explanation around it. No code fences.
"""


# Workflow-specific framing layered on top of the base SOUL.
_ACTION_SOULS = {
    "route": (
        "\nTASK: full intake. Produce the complete envelope (outcome_frame, "
        "persona_route, issue_body, needs_you_questions).\n"
    ),
    "frame_outcome": (
        "\nTASK: outcome framing only. Fill `outcome_frame` thoroughly. "
        "Set `persona_route` to just the three core personas. Leave "
        "`issue_body` as a one-paragraph stub. Use `needs_you_questions` "
        "to surface anything that blocks a clean success metric.\n"
    ),
    "route_personas": (
        "\nTASK: persona routing only. Fill `persona_route` with the "
        "specialists this work needs, in order, with one-line `why` "
        "lines. Provide a minimal `outcome_frame` and a one-paragraph "
        "`issue_body` placeholder. Surface routing ambiguity in "
        "`needs_you_questions`.\n"
    ),
    "draft_issue": (
        "\nTASK: issue draft. Fill `issue_body` as a complete, paste-ready "
        "markdown body in the kit's expected shape. The other fields "
        "should still be present and consistent with the body.\n"
    ),
}


def _system_prompt(action: str, domain: str | None, constraints: str | None) -> str:
    parts = [_SOUL_BASE, _ACTION_SOULS.get(action, _ACTION_SOULS["route"])]
    if domain:
        parts.append(
            f"\nDOMAIN HINT: this work sits in the **{domain.strip()}** "
            "area. Bias persona routing accordingly. (E.g. `d365` → lead "
            "with D365 Developer; `ai` → AI Specialist + Architect; "
            "`power-platform` → Power Platform Dev; `analytics` → "
            "Analytics Developer + Data Analyst.)\n"
        )
    if constraints:
        parts.append(
            "\nCONSTRAINTS (carry into outcome_frame and issue_body):\n"
            "<constraints>\n" + constraints.strip() + "\n</constraints>\n"
        )
    return "".join(parts)


def _user_prompt(action: str, goal: str) -> str:
    g = (goal or "").strip()
    if action == "frame_outcome":
        return f"Frame the outcome for this request:\n\n{g}"
    if action == "route_personas":
        return f"Route the right personas for this request:\n\n{g}"
    if action == "draft_issue":
        return f"Draft the GitHub issue body for this request:\n\n{g}"
    return f"Plan this request end-to-end:\n\n{g}"


def _parse_envelope(raw: str) -> dict:
    """Best-effort JSON extraction. Models occasionally wrap in fences."""
    s = (raw or "").strip()
    if s.startswith("```"):
        # strip any ```json fence
        s = s.split("\n", 1)[1] if "\n" in s else s
        if s.endswith("```"):
            s = s[: -3]
        s = s.strip()
    # Find the first { and the last } if there's leading/trailing prose.
    i, j = s.find("{"), s.rfind("}")
    if i != -1 and j != -1 and j > i:
        s = s[i: j + 1]
    return json.loads(s)


def _ensure_core_personas(envelope: dict) -> dict:
    """Belt-and-suspenders: enforce the kit's meta-rule that the three
    core personas are always present. Append any missing ones at order=0."""
    route = envelope.get("persona_route") or []
    present = {(r.get("persona") or "").strip() for r in route if isinstance(r, dict)}
    appended = []
    for core in _CORE_PERSONAS:
        if core not in present:
            appended.append({
                "persona": core,
                "why": "Core persona — always included per the kit's meta-rule.",
                "order": 0,
            })
    if appended:
        envelope["persona_route"] = appended + list(route)
    return envelope


# ─── BasicAgent ──────────────────────────────────────────────────────────


def _brainstem_ai(messages):
    """Ask the AI of the Brainstem this skill runs in. (`python brainstem.py` runs the engine as __main__.)"""
    why = "there is no Brainstem here"
    for host in ("__main__", "brainstem"):
        ask = getattr(sys.modules.get(host), "call_copilot", None)
        if ask:
            try:
                answer = ask(messages)  # (the answer, the name of the model)
                answer = answer[0] if isinstance(answer, tuple) else answer
                text = answer["choices"][0]["message"].get("content")
                if (text or "").strip():
                    return text
                why = "it gave an empty answer"
            except Exception as e:
                why = str(e)
    raise RuntimeError(f"The AI can't be reached ({why}). Check that this runs in a Brainstem you are signed in to, then ask again.")


class AgentTeamAgent(BasicAgent):
    def __init__(self):
        self.name = "AgentTeam"
        self.metadata = {
            "name": self.name,
            "description": (
                "Plan a project the way the Agent Team Starter Kit would: "
                "frame the outcome, route the right personas, and emit a "
                "paste-ready GitHub issue body. Pass `goal` (required) "
                "and optionally `action`, `domain`, `constraints`. "
                "Returns a JSON envelope with outcome_frame, "
                "persona_route, issue_body, and needs_you_questions."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["route", "frame_outcome", "route_personas", "draft_issue"],
                        "description": "Which slice of the plan to produce. Default: route (the full envelope).",
                    },
                    "goal": {
                        "type": "string",
                        "description": "The raw project request. What does the team need to deliver?",
                    },
                    "domain": {
                        "type": "string",
                        "description": "Optional domain hint to bias persona routing: d365, ai, power-platform, analytics, generic.",
                    },
                    "constraints": {
                        "type": "string",
                        "description": "Optional constraints: deadlines, budget, compliance, must-use stack, must-not-use, etc.",
                    },
                },
                "required": ["goal"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs) -> str:
        action = (kwargs.get("action") or "route").strip()
        if action not in _ACTION_SOULS:
            return json.dumps({
                "error": f"unknown action: {action!r}",
                "valid_actions": list(_ACTION_SOULS.keys()),
            })

        goal = (kwargs.get("goal") or "").strip()
        if not goal:
            return json.dumps({
                "error": "goal is required — describe the work the team should plan.",
            })

        domain = kwargs.get("domain")
        constraints = kwargs.get("constraints")

        system = _system_prompt(action, domain, constraints)
        user = _user_prompt(action, goal)

        try:
            from utils.llm import call_llm
        except Exception:
            call_llm = _brainstem_ai  # the standard Brainstem has no utils.llm

        messages = [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ]
        try:
            raw = call_llm(messages)
        except Exception as e:
            return json.dumps({"error": f"LLM error: {e}"})

        try:
            envelope = _parse_envelope(raw)
        except Exception:
            return json.dumps({
                "error": "model did not return JSON",
                "raw": raw,
            })

        envelope = _ensure_core_personas(envelope)
        envelope["_meta"] = {
            "action": action,
            "based_on": "billwhalenmsft/agent-team-starter-kit",
            "rapp": "@kody-w/agent_team",
        }
        return json.dumps(envelope, indent=2)
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
