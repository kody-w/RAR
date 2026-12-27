---
name: "rar-cat-agent-skills-cowork-consumption-advisor"
description: "Turn Microsoft 365 Cost Management exports into an interactive Cowork and Work IQ consumption report, with service breakdowns, spending-limit analysis, forecasts, and evidence-backed recommendations."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/cowork_consumption_advisor", "rar_sha256": "e882e573d2c06bd2ac6bfb3de79463fd4916079832e8a1bd33ebc3a1c249b556", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Bojan Buhac", "tags": ["cowork", "work_iq", "copilot_credits", "consumption", "cost_management", "finops", "dashboard", "analysis"]}
---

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
