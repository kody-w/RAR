---
name: "rappstore-kody-w-agent-team-singleton"
description: "Plan a project the way the Agent Team Starter Kit would: frame the outcome, route the right personas, and emit a paste-ready GitHub issue body. Pass `goal` (required) and optionally `action`, `domain`, `constraints`. Returns a JSON envelope with outcome_frame, persona_route, issue_body, and needs_you_questions."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/agent-team-singleton", "rar_sha256": "c950b295557f7d25471aeff87b5caac9b51cf49633d9f71108c6e80d24db947f", "source_kind": "federated-rapplication", "source_commit": null, "version": "0.1.0", "author": "@kody-w", "tags": ["rapplication", "agent-team", "persona-routing", "outcome-first", "github-issues", "azure", "planning"]}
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
LLM tool call, or `/api/binder/agent`. UI mounts via the cartridge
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_team_agent.py` and embedded as the fenced Python below (sha256 c950b295557f7d25…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_team_agent.py` first:

```bash
python3 agent_team_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agent_team_agent.py   # or on stdin
python3 agent_team_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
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
LLM tool call, or `/api/binder/agent`. UI mounts via the cartridge
protocol.

Inspired by `billwhalenmsft/agent-team-starter-kit`. Published under
`@kody-w`.
"""
from __future__ import annotations

import json

try:
    from agents.basic_agent import BasicAgent
except ImportError:  # pragma: no cover — cloud / openrappter fallback
    try:
        from basic_agent import BasicAgent  # type: ignore
    except ImportError:
        from openrappter.agents.basic_agent import BasicAgent  # type: ignore


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/agent_team",
    "display_name": "AgentTeam",
    "version": "0.1.0",
    "description": (
        "The persona-routing brain of the Agent Team Starter Kit as a "
        "single agent. Given a project goal, returns the outcome frame, "
        "persona route, paste-ready GitHub issue body, and the "
        "needs-you questions the team would surface."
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
        except Exception as e:
            return json.dumps({"error": f"LLM dispatch unavailable: {e}"})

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
