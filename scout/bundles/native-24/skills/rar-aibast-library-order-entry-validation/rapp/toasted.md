---
name: "rar-aibast-library-order-entry-validation"
description: "Points to \"Order Entry Validation Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Turn inbound customer purchase orders into validated draft sales orders: extract every PO field, check prices and terms against the accepted quote, catch invalid product configurations, classify the order, and hand a specialist a draft with each exception called out before entry."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/order_entry_validation", "rar_sha256": "d8f556985b908814853a4eee653d3f9189caa34c7092f3a09685f9b604cd052d", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["manufacturing", "order_entry", "purchase_order", "quote_validation", "sales_operations", "erp"]}
---

Order Entry Validation Agent — Points to "Order Entry Validation Agent" in "AIBAST Agents Library" and doesn't do it itself: Turn inbound customer purchase orders into validated draft sales orders: extract every PO field, check prices and terms against the accepted quote, catch invalid product configurations, classify the order, and hand a specialist a draft with each exception called out before entry.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `order_entry_validation_agent.py` and embedded as the fenced Python below (sha256 d8f556985b908814…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `order_entry_validation_agent.py` first:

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
Order Entry Validation Agent — Points to "Order Entry Validation Agent" in "AIBAST Agents Library" and doesn't do it itself: Turn inbound customer purchase orders into validated draft sales orders: extract every PO field, check prices and terms against the accepted quote, catch invalid product configurations, classify the order, and hand a specialist a draft with each exception called out before entry.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Order Entry Validation Agent',
    "description": 'Points to "Order Entry Validation Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Turn inbound customer purchase orders into validated draft sales orders: extract every PO field, check prices and terms against the accepted quote, catch invalid product configurations, classify the order, and hand a specialist a draft with each exception called out before entry.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(OrderEntryValidation().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
