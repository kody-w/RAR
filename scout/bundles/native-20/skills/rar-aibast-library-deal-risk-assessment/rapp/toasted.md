---
name: "rar-aibast-library-deal-risk-assessment"
description: "Points to \"Deal Risk Assessment\" in \"AIBAST Agents Library\" and doesn't do it itself: Multi-factor risk scoring, risk matrices, mitigation planning, and risk trend tracking for pipeline deals."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/deal_risk_assessment", "rar_sha256": "a9854ae05a2d165b1d9a670bf43c1373fa8708cd05c99a797bc94bbd5943aa7f", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "risk_assessment", "deal_progression", "pipeline"]}
---

Deal Risk Assessment — Points to "Deal Risk Assessment" in "AIBAST Agents Library" and doesn't do it itself: Multi-factor risk scoring, risk matrices, mitigation planning, and risk trend tracking for pipeline deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deal_risk_assessment_agent.py` and embedded as the fenced Python below (sha256 a9854ae05a2d165b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deal_risk_assessment_agent.py` first:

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
Deal Risk Assessment — Points to "Deal Risk Assessment" in "AIBAST Agents Library" and doesn't do it itself: Multi-factor risk scoring, risk matrices, mitigation planning, and risk trend tracking for pipeline deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Deal Risk Assessment',
    "description": 'Points to "Deal Risk Assessment" in "AIBAST Agents Library" and doesn\'t do it itself: Multi-factor risk scoring, risk matrices, mitigation planning, and risk trend tracking for pipeline deals.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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

    def _signpost(self):
        """First in every answer: this file only points to the real one."""
        src = __manifest__["source"]
        return [
            f"This file doesn't do this job. It points to {__manifest__['display_name']} "
            f"in {src['source_name']}: {src['upstream_url']}",
            "Tell your person that, and use the real one from there. Below are only "
            "general steps for this kind of work, not its instructions.",
            "",
        ]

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
            "RAR carries this recipe as its library wrote it. The link above "
            "leads to the source."
            if _SPEC.get("recipe") else
            "RAR only points to this. Open the link above to get the real one.",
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
            return "\n".join(self._signpost() + [self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._signpost() + self._plan(subject, kwargs))

        if op == "run":
            lines = self._signpost() + self._plan(subject, kwargs)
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
