---
name: "rar-aibast-library-supplier-risk-monitoring"
description: "Points to \"Supply Risk Monitoring Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Analyze a fixed synthetic supplier-risk snapshot and recommend review-ready mitigation options. Never contact suppliers, change sourcing, place orders, or approve procurement action."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/supplier_risk_monitoring", "rar_sha256": "cea780de257e530eb5653bc6d8f6df0d0c6891bf9df2ddacbf974dddd48f60a6", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["supplier", "risk", "procurement", "supply_chain", "manufacturing"]}
---

Supply Risk Monitoring Agent — Points to "Supply Risk Monitoring Agent" in "AIBAST Agents Library" and doesn't do it itself: Analyze a fixed synthetic supplier-risk snapshot and recommend review-ready mitigation options. Never contact suppliers, change sourcing, place orders, or approve procurement action.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/supplier_risk_monitoring_stack/supplier_risk_monitoring_agent.py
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
    "criteria": {
      "description": "Optional. The standard to review against, if narrower than the default.",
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
      "description": "What is being reviewed \u2014 a file path, URL, document or system.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `supplier_risk_monitoring_agent.py` and embedded as the fenced Python below (sha256 cea780de257e530e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `supplier_risk_monitoring_agent.py` first:

```bash
python3 supplier_risk_monitoring_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 supplier_risk_monitoring_agent.py   # or on stdin
python3 supplier_risk_monitoring_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/supplier_risk_monitoring_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/supplier_risk_monitoring_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/supplier_risk_monitoring/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Supply Risk Monitoring Agent — Points to "Supply Risk Monitoring Agent" in "AIBAST Agents Library" and doesn't do it itself: Analyze a fixed synthetic supplier-risk snapshot and recommend review-ready mitigation options. Never contact suppliers, change sourcing, place orders, or approve procurement action.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/supplier_risk_monitoring_stack/supplier_risk_monitoring_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/supplier_risk_monitoring',
    "version": '3.0.1',
    "display_name": 'Supply Risk Monitoring Agent',
    "description": 'Points to "Supply Risk Monitoring Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Analyze a fixed synthetic supplier-risk snapshot and recommend review-ready mitigation options. Never contact suppliers, change sourcing, place orders, or approve procurement action.',
    "author": 'AIBAST',
    "tags": ['supplier', 'risk', 'procurement', 'supply_chain', 'manufacturing'],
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
        "upstream_slug": 'supplier-risk-monitoring',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/supplier_risk_monitoring_stack/supplier_risk_monitoring_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '97f21a30725101ec',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/manufacturing_stacks/supplier_risk_monitoring_stack/supplier_risk_monitoring_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.75, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:risk', 'word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class SupplierRiskMonitoring(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SupplierRiskMonitoring'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'criteria': {'description': 'Optional. The standard to review against, if narrower than the default.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being reviewed — a file path, URL, document or system.', 'type': 'string'}},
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
    print(SupplierRiskMonitoring().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
