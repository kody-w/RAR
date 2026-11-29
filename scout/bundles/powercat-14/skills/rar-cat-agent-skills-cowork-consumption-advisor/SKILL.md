---
name: "rar-cat-agent-skills-cowork-consumption-advisor"
description: "Turn Microsoft 365 Cost Management exports into an interactive Cowork and Work IQ consumption report, with service breakdowns, spending-limit analysis, forecasts, and evidence-backed recommendations."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/cowork_consumption_advisor", "rar_sha256": "178d4c27e759fa24b3032676a1c19f302ece8181bc7f150ce60a98d398039363", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.0", "author": "Bojan Buhac", "tags": ["cowork", "work_iq", "copilot_credits", "consumption", "cost_management", "finops", "dashboard", "analysis"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#cowork-consumption-advisor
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `cowork_consumption_advisor_agent.py` and embedded as the fenced Python below (sha256 178d4c27e759fa24…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `cowork_consumption_advisor_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#cowork-consumption-advisor
  Upstream author: Bojan Buhac
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/cowork_consumption_advisor',
    "version": '3.0.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#cowork-consumption-advisor',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '45ffdc3542918e18',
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
