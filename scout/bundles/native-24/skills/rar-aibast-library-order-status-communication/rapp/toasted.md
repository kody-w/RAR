---
name: "rar-aibast-library-order-status-communication"
description: "Analyze a fixed synthetic order snapshot and prepare review-ready status, delay, recovery, and customer-message drafts. Never send a customer update or change an order, shipment, or production schedule."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/order_status_communication", "rar_sha256": "75babeb58e390d516efaa0eb9fb583edf77cb07e3c9a3d08d21a1e89c47ef767", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["orders", "communication", "shipment", "customer_service", "manufacturing"]}
---

Order Status Communications Agent — Analyze a fixed synthetic order snapshot and prepare review-ready status, delay, recovery, and customer-message drafts. Never send a customer update or change an order, shipment, or production schedule.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/order_status_communication_stack/order_status_communication_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `order_status_communication_agent.py` and embedded as the fenced Python below (sha256 75babeb58e390d51…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `order_status_communication_agent.py` first:

```bash
python3 order_status_communication_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 order_status_communication_agent.py   # or on stdin
python3 order_status_communication_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/order_status_communication_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/order_status_communication_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/order_status_communication/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Order Status Communications Agent — Analyze a fixed synthetic order snapshot and prepare review-ready status, delay, recovery, and customer-message drafts. Never send a customer update or change an order, shipment, or production schedule.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/order_status_communication_stack/order_status_communication_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/order_status_communication',
    "version": '3.1.0',
    "display_name": 'Order Status Communications Agent',
    "description": 'Analyze a fixed synthetic order snapshot and prepare review-ready status, delay, recovery, and customer-message drafts. Never send a customer update or change an order, shipment, or production schedule.',
    "author": 'AIBAST',
    "tags": ['orders', 'communication', 'shipment', 'customer_service', 'manufacturing'],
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
        "upstream_slug": 'order-status-communication',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/order_status_communication_stack/order_status_communication_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '653ce2d6c2657abb',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/manufacturing_stacks/order_status_communication_stack/order_status_communication_agent.py'},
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.4, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:communication'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class OrderStatusCommunication(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'OrderStatusCommunication'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(OrderStatusCommunication().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
