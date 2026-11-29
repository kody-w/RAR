---
name: "rar-aibast-library-order-entry-validation"
description: "Turn inbound customer purchase orders into validated draft sales orders: extract every PO field, check prices and terms against the accepted quote, catch invalid product configurations, classify the order, and hand a specialist a draft with each exception called out before entry."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/order_entry_validation", "rar_sha256": "ea1b42679ef4da90ef45a0b0e9760b168fdeafa919a718b81f804fe4b5c7bcd6", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["manufacturing", "order_entry", "purchase_order", "quote_validation", "sales_operations", "erp"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/order_entry_validation`. The original RAPP
agent is preserved byte-for-byte in `order_entry_validation_agent.py` and in the RCI capsule.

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
