---
name: "rar-aibast-library-order-entry-validation"
description: "Turn inbound customer purchase orders into validated draft sales orders: extract every PO field, check prices and terms against the accepted quote, catch invalid product configurations, classify the order, and hand a specialist a draft with each exception called out before entry."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/order_entry_validation", "rar_sha256": "ea1b42679ef4da90ef45a0b0e9760b168fdeafa919a718b81f804fe4b5c7bcd6", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["manufacturing", "order_entry", "purchase_order", "quote_validation", "sales_operations", "erp"]}
---

Order Entry Validation Agent — Turn inbound customer purchase orders into validated draft sales orders: extract every PO field, check prices and terms against the accepted quote, catch invalid product configurations, classify the order, and hand a specialist a draft with each exception called out before entry.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/order_entry_validation_stack/order_entry_validation_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `order_entry_validation_agent.py` and embedded as the fenced Python below (sha256 ea1b42679ef4da90…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `order_entry_validation_agent.py` first:

```bash
python3 order_entry_validation_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 order_entry_validation_agent.py   # or on stdin
python3 order_entry_validation_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/order_entry_validation_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/order_entry_validation_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/order_entry_validation/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Order Entry Validation Agent — Turn inbound customer purchase orders into validated draft sales orders: extract every PO field, check prices and terms against the accepted quote, catch invalid product configurations, classify the order, and hand a specialist a draft with each exception called out before entry.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/order_entry_validation_stack/order_entry_validation_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/order_entry_validation',
    "version": '3.0.0',
    "display_name": 'Order Entry Validation Agent',
    "description": 'Turn inbound customer purchase orders into validated draft sales orders: extract every PO field, check prices and terms against the accepted quote, catch invalid product configurations, classify the order, and hand a specialist a draft with each exception called out before entry.',
    "author": 'AIBAST',
    "tags": ['manufacturing', 'order_entry', 'purchase_order', 'quote_validation', 'sales_operations', 'erp'],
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
        "upstream_slug": 'order-entry-validation',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/order_entry_validation_stack/order_entry_validation_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '36a38519285e746e',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/manufacturing_stacks/order_entry_validation_stack/order_entry_validation_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.4, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against', 'word:check'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class OrderEntryValidation(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'OrderEntryValidation'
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
    print(OrderEntryValidation().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
