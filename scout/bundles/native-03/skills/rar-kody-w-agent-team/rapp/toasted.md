---
name: "rar-kody-w-agent-team"
description: "Plan a project the way the Agent Team Starter Kit would: frame the outcome, route the right personas, and emit a paste-ready GitHub issue body. Pass `goal` (required) and optionally `action`, `domain`, `constraints`. Returns a JSON envelope with outcome_frame, persona_route, issue_body, and needs_you_questions."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/agent_team_agent", "rar_sha256": "5da3b3f1eced222dc967b5a9164a9e2937091fc5261dc6c614d945b0841b38f0", "source_kind": "rar-agent", "source_commit": "a251873a89ea96f8a69e902d71c9257ed9b48527", "version": "0.1.3", "author": "@kody-w", "tags": ["rapplication", "agent-team", "persona-routing", "outcome-first", "github-issues", "azure", "planning"]}
---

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
