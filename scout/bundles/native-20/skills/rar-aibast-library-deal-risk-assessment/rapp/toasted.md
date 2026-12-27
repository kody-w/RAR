---
name: "rar-aibast-library-deal-risk-assessment"
description: "Multi-factor risk scoring, risk matrices, mitigation planning, and risk trend tracking for pipeline deals."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/deal_risk_assessment", "rar_sha256": "b0222cc952033bee9bffb14dd609442ce0475b95cc2c452902e21dd7552c6b6a", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "risk_assessment", "deal_progression", "pipeline"]}
---

Deal Risk Assessment — Multi-factor risk scoring, risk matrices, mitigation planning, and risk trend tracking for pipeline deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_risk_assessment_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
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
      "description": "The process to automate.",
      "type": "string"
    },
    "trigger": {
      "description": "Optional. What starts it \u2014 schedule, event or manual.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deal_risk_assessment_agent.py` and embedded as the fenced Python below (sha256 b0222cc952033bee…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deal_risk_assessment_agent.py` first:

```bash
python3 deal_risk_assessment_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 deal_risk_assessment_agent.py   # or on stdin
python3 deal_risk_assessment_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/deal_risk_assessment_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/deal_risk_assessment_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/deal_risk_assessment/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Deal Risk Assessment — Multi-factor risk scoring, risk matrices, mitigation planning, and risk trend tracking for pipeline deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_risk_assessment_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/deal_risk_assessment',
    "version": '3.0.0',
    "display_name": 'Deal Risk Assessment',
    "description": 'Multi-factor risk scoring, risk matrices, mitigation planning, and risk trend tracking for pipeline deals.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'risk_assessment', 'deal_progression', 'pipeline'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'deal-risk-assessment',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_risk_assessment_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'bb65a4b35b0f42bc',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_risk_assessment_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:pipeline', 'word:pipeline'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class DealRiskAssessment(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DealRiskAssessment'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The process to automate.', 'type': 'string'}, 'trigger': {'description': 'Optional. What starts it — schedule, event or manual.', 'type': 'string'}},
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
    print(DealRiskAssessment().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
