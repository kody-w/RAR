---
name: "rar-aibast-library-order-status-communication"
description: "Analyze a fixed synthetic order snapshot and prepare review-ready status, delay, recovery, and customer-message drafts. Never send a customer update or change an order, shipment, or production schedule."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/order_status_communication", "rar_sha256": "75babeb58e390d516efaa0eb9fb583edf77cb07e3c9a3d08d21a1e89c47ef767", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["orders", "communication", "shipment", "customer_service", "manufacturing"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/order_status_communication`. The original RAPP
agent is preserved byte-for-byte in `order_status_communication_agent.py` and in the RCI capsule.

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
