---
name: "rar-aibast-library-order-status-communication"
description: "Points to \"Order Status Communications Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Analyze a fixed synthetic order snapshot and prepare review-ready status, delay, recovery, and customer-message drafts. Never send a customer update or change an order, shipment, or production schedule."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/order_status_communication", "rar_sha256": "3dbafc1527d6f9527edbeb56da917380c9a3857929af228d81e35c123f55a4d6", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["orders", "communication", "shipment", "customer_service", "manufacturing"]}
---

Order Status Communications Agent — Points to "Order Status Communications Agent" in "AIBAST Agents Library" and doesn't do it itself: Analyze a fixed synthetic order snapshot and prepare review-ready status, delay, recovery, and customer-message drafts. Never send a customer update or change an order, shipment, or production schedule.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `order_status_communication_agent.py` and embedded as the fenced Python below (sha256 3dbafc1527d6f952…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `order_status_communication_agent.py` first:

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
Order Status Communications Agent — Points to "Order Status Communications Agent" in "AIBAST Agents Library" and doesn't do it itself: Analyze a fixed synthetic order snapshot and prepare review-ready status, delay, recovery, and customer-message drafts. Never send a customer update or change an order, shipment, or production schedule.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.1.1',
    "display_name": 'Order Status Communications Agent',
    "description": 'Points to "Order Status Communications Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Analyze a fixed synthetic order snapshot and prepare review-ready status, delay, recovery, and customer-message drafts. Never send a customer update or change an order, shipment, or production schedule.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(OrderStatusCommunication().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
