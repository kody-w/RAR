---
name: "rar-aibast-library-supplier-risk-monitoring"
description: "Analyze a fixed synthetic supplier-risk snapshot and recommend review-ready mitigation options. Never contact suppliers, change sourcing, place orders, or approve procurement action."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/supplier_risk_monitoring", "rar_sha256": "516ab85b61fd849637fe919c15bbbf2bd081df982707efb472be1dcbdd56febc", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["supplier", "risk", "procurement", "supply_chain", "manufacturing"]}
---

Supply Risk Monitoring Agent — Analyze a fixed synthetic supplier-risk snapshot and recommend review-ready mitigation options. Never contact suppliers, change sourcing, place orders, or approve procurement action.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `supplier_risk_monitoring_agent.py` and embedded as the fenced Python below (sha256 516ab85b61fd8496…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `supplier_risk_monitoring_agent.py` first:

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
Supply Risk Monitoring Agent — Analyze a fixed synthetic supplier-risk snapshot and recommend review-ready mitigation options. Never contact suppliers, change sourcing, place orders, or approve procurement action.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.0',
    "display_name": 'Supply Risk Monitoring Agent',
    "description": 'Analyze a fixed synthetic supplier-risk snapshot and recommend review-ready mitigation options. Never contact suppliers, change sourcing, place orders, or approve procurement action.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(SupplierRiskMonitoring().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
