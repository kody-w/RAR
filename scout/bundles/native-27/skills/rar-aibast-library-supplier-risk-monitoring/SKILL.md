---
name: "rar-aibast-library-supplier-risk-monitoring"
description: "Analyze a fixed synthetic supplier-risk snapshot and recommend review-ready mitigation options. Never contact suppliers, change sourcing, place orders, or approve procurement action."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/supplier_risk_monitoring", "rar_sha256": "516ab85b61fd849637fe919c15bbbf2bd081df982707efb472be1dcbdd56febc", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["supplier", "risk", "procurement", "supply_chain", "manufacturing"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/supplier_risk_monitoring`. The original RAPP
agent is preserved byte-for-byte in `supplier_risk_monitoring_agent.py` and in the RCI capsule.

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
