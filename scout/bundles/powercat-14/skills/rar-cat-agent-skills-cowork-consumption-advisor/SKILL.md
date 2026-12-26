---
name: "rar-cat-agent-skills-cowork-consumption-advisor"
description: "Turn Microsoft 365 Cost Management exports into an interactive Cowork and Work IQ consumption report, with service breakdowns, spending-limit analysis, forecasts, and evidence-backed recommendations."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/cowork_consumption_advisor", "rar_sha256": "e882e573d2c06bd2ac6bfb3de79463fd4916079832e8a1bd33ebc3a1c249b556", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Bojan Buhac", "tags": ["cowork", "work_iq", "copilot_credits", "consumption", "cost_management", "finops", "dashboard", "analysis"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/cowork_consumption_advisor`. The original RAPP
agent is preserved byte-for-byte in `cowork_consumption_advisor_agent.py` and in the RCI capsule.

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

Cowork & Work IQ Consumption Advisor — Turn Microsoft 365 Cost Management exports into an interactive Cowork and Work IQ consumption report, with service breakdowns, spending-limit analysis, forecasts, and evidence-backed recommendations.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/cowork-consumption-advisor/
  Upstream author: Bojan Buhac
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "data_source": {
      "description": "Optional. Where the evidence comes from.",
      "type": "string"
    },
    "operation": {
      "description": "What to do: run, plan, checklist, describe.",
      "enum": [
        "run",
        "plan",
        "checklist",
        "describe"
      ],
      "type": "string"
    },
    "subject": {
      "description": "The question to answer, stated as a question.",
      "type": "string"
    }
  },
  "required": [
    "operation"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `cowork_consumption_advisor_agent.py` and embedded as the fenced Python below (sha256 e882e573d2c06bd2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `cowork_consumption_advisor_agent.py` first:

```bash
python3 cowork_consumption_advisor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 cowork_consumption_advisor_agent.py   # or on stdin
python3 cowork_consumption_advisor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/cowork_consumption_advisor_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/cowork_consumption_advisor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/cowork_consumption_advisor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Cowork & Work IQ Consumption Advisor — Turn Microsoft 365 Cost Management exports into an interactive Cowork and Work IQ consumption report, with service breakdowns, spending-limit analysis, forecasts, and evidence-backed recommendations.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/cowork-consumption-advisor/
  Upstream author: Bojan Buhac
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/cowork_consumption_advisor',
    "version": '3.0.1',
    "display_name": 'Cowork & Work IQ Consumption Advisor',
    "description": 'Turn Microsoft 365 Cost Management exports into an interactive Cowork and Work IQ consumption report, with service breakdowns, spending-limit analysis, forecasts, and evidence-backed recommendations.',
    "author": 'Bojan Buhac',
    "tags": ['cowork', 'work_iq', 'copilot_credits', 'consumption', 'cost_management', 'finops', 'dashboard', 'analysis'],
    "category": 'analysis',
    "quality_tier": "frontier",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'cat-agent-skills',
        "source_name": 'CAT Agent Skills',
        "source_url": 'https://microsoft.github.io/cat-agent-skills/',
        "upstream_slug": 'cowork-consumption-advisor',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/cowork-consumption-advisor/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'd25ab6a0f4eb5f25',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
}


try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name = name
            self.metadata = metadata


# The toasted capability, generated by @kody-w/skill_toaster_agent. A licensed
# recipe entry carries the upstream recipe verbatim (with attribution) in
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.667, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:analysis'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class CoworkConsumptionAdvisor(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CoworkConsumptionAdvisor'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'data_source': {'description': 'Optional. Where the evidence comes from.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The question to answer, stated as a question.', 'type': 'string'}},
                "required": ["operation"],
            },
        }
        super().__init__(self.name, self.metadata)

    # ── helpers ─────────────────────────────────────────────────────────

    def _subject(self, kwargs):
        for key in ("subject", "input", "target", "topic"):
            value = str(kwargs.get(key) or "").strip()
            if value:
                return value
        return ""

    def _header(self, subject):
        label = subject or f"<no {_SPEC['subject_label']} supplied>"
        return f"{_SPEC['verb']}: {label}"

    def _context(self, kwargs):
        extras = []
        for key in _SPEC["params"]:
            if key == "subject":
                continue
            value = str(kwargs.get(key) or "").strip()
            if value:
                extras.append(f"{key}: {value}")
        return extras

    def _plan(self, subject, kwargs):
        lines = [self._header(subject)]
        extras = self._context(kwargs)
        if extras:
            lines += ["", "Context:"] + [f"  {e}" for e in extras]
        lines += ["", "Procedure:"]
        lines += [f"  {i}. {step}" for i, step in enumerate(_SPEC["steps"], 1)]
        if not subject:
            lines += [
                "",
                f"Pass subject=\u0022...\u0022 to bind this procedure to a "
                f"specific {_SPEC['subject_label']}.",
            ]
        return lines

    def _checklist(self):
        return ["Acceptance checks:"] + [f"  [ ] {c}" for c in _SPEC["checks"]]

    def _provenance(self):
        src = __manifest__["source"]
        lines = [
            f"{__manifest__['display_name']} (v{__manifest__['version']})",
            "",
            __manifest__["description"],
            "",
            f"Capability shape: {_SPEC['archetype']} "
            f"(confidence {_SPEC['confidence']})",
        ]
        platforms = __manifest__.get("platforms") or []
        if platforms:
            lines.append("Runs on:          " + ", ".join(platforms))
        lines += [
            "",
            f"Indexed from:     {src['source_name']}",
            f"Upstream entry:   {src['upstream_url']}",
            f"Upstream author:  {__manifest__['author']}",
            "",
            "RAR indexes this capability and implements its method; the "
            "upstream library remains the authority for its own instructions. "
            "Open the link above to get those from the source.",
        ]
        return lines

    # ── recipe entries: the upstream recipe, verbatim, deterministic ─────

    def _recipe_context(self, kwargs):
        extras = []
        subject = self._subject(kwargs)
        if subject:
            extras.append(f"subject: {subject}")
        for key in _SPEC["params"]:
            value = str(kwargs.get(key) or "").strip()
            if value:
                extras.append(f"{key}: {value}")
        return extras

    def _recipe_prompt(self, kwargs):
        r = _SPEC["recipe"]
        lines = [r["prompt"]]
        extras = self._recipe_context(kwargs)
        if extras:
            lines += ["", "Context supplied by the caller:"] + [f"- {e}" for e in extras]
        return lines

    def _recipe_attribution(self):
        src = __manifest__["source"]
        r = _SPEC["recipe"]
        who = ", ".join(r.get("authors") or []) or __manifest__["author"]
        return [
            f"Recipe: {__manifest__['display_name']} — by {who}, {src['source_name']} "
            f"({src['license']}). Source: {src['upstream_url']}",
        ]

    def _perform_recipe(self, op, kwargs):
        r = _SPEC["recipe"]
        ref = _SPEC.get("refinement") or {}
        if op == "prompt":
            return "\n".join(self._recipe_prompt(kwargs) + [""] + self._recipe_attribution())
        if op == "plan":
            lines = [f"Steps for {__manifest__['display_name']} on {r['platform']}:"]
            lines += [f"  {i}. {s}" for i, s in enumerate(r["steps"], 1)]
            return "\n".join(lines + [""] + self._recipe_attribution())
        if op == "checklist":
            lines = ["Before you run it:"] + [f"  [ ] {p}" for p in r["prerequisites"]]
            if r.get("expected_output"):
                lines += ["", "Done when:", f"  [ ] {r['expected_output']}"]
            return "\n".join(lines + [""] + self._recipe_attribution())
        if op == "describe":
            lines = self._provenance()
            if ref.get("when_to_use"):
                lines += ["", f"When to use: {ref['when_to_use']}"]
            if ref.get("example_request"):
                lines += [f"Ask for it like: {ref['example_request']}"]
            if ref.get("inputs"):
                lines += ["", "It will ask you for:"] + [f"  - {i['name']}: {i['description']}" for i in ref["inputs"]]
            if r.get("business_value"):
                lines += ["", f"Why it matters: {r['business_value']}"]
            return "\n".join(lines)
        if op == "run":
            lines = [f"{__manifest__['display_name']} — run on {r['platform']}", ""]
            if r.get("what_it_does"):
                lines += [r["what_it_does"], ""]
            lines += [f"Prompt (paste into {r['platform']}):", ""] + self._recipe_prompt(kwargs) + [""]
            lines += ["Procedure:"] + [f"  {i}. {s}" for i, s in enumerate(r["steps"], 1)] + [""]
            lines += ["Acceptance checks:"] + [f"  [ ] {c}" for c in _SPEC["checks"]] + [""]
            lines += [f"Deliverable: {_SPEC['deliverable']}", ""]
            if r.get("tenant_caveat"):
                lines += [f"Verified upstream: {r['tenant_caveat']}", ""]
            return "\n".join(lines + self._recipe_attribution())
        return (
            f"Unknown operation {op!r}. Valid operations: "
            + ", ".join(_SPEC["operations"])
        )

    # ── entry point ─────────────────────────────────────────────────────

    def perform(self, **kwargs):
        """Run the toasted capability. Always returns a string."""
        op = str(kwargs.get("operation") or "run").strip().lower()
        subject = self._subject(kwargs)

        if _SPEC.get("recipe"):
            return self._perform_recipe(op, kwargs)

        if op == "describe":
            return "\n".join(self._provenance())

        if op == "checklist":
            return "\n".join([self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._plan(subject, kwargs))

        if op == "run":
            lines = self._plan(subject, kwargs)
            lines += [""] + self._checklist()
            lines += ["", f"Deliverable: {_SPEC['deliverable']}"]
            lines += ["", f"Source: {__manifest__['source']['upstream_url']}"]
            return "\n".join(lines)

        return (
            f"Unknown operation {op!r}. Valid operations: "
            + ", ".join(_SPEC["operations"])
        )


if __name__ == "__main__":
    print(CoworkConsumptionAdvisor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
