---
name: "rar-cat-agent-skills-supplier-disruption"
description: "Get ahead of a supply problem: take a late PO, shipment delay or supplier notice, map the shortage through BOM where-used to the affected products, lines, open orders and at-risk dates, recommend expedite / substitute / reschedule, and draft both the supplier follow-up and the internal escalation brief."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/supplier_disruption", "rar_sha256": "ba3e333ec62c23f0fbc504c1f406ea49eea8b13656fbb29892a49c0c27842788", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.4.4", "author": "Microsoft", "tags": ["supply_chain", "procurement", "shortage", "po", "erp", "mrp"]}
---

Supplier Disruption Assist — Get ahead of a supply problem: take a late PO, shipment delay or supplier notice, map the shortage through BOM where-used to the affected products, lines, open orders and at-risk dates, recommend expedite / substitute / reschedule, and draft both the supplier follow-up and the internal escalation brief.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/supplier-disruption/
  Upstream author: Microsoft
  Upstream version: 1.4.3
  Licence        : unverified (unverified — indexed, never republished)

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `supplier_disruption_agent.py` and embedded as the fenced Python below (sha256 ba3e333ec62c23f0…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `supplier_disruption_agent.py` first:

```bash
python3 supplier_disruption_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 supplier_disruption_agent.py   # or on stdin
python3 supplier_disruption_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/supplier_disruption_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/supplier_disruption_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/supplier_disruption/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Supplier Disruption Assist — Get ahead of a supply problem: take a late PO, shipment delay or supplier notice, map the shortage through BOM where-used to the affected products, lines, open orders and at-risk dates, recommend expedite / substitute / reschedule, and draft both the supplier follow-up and the internal escalation brief.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/supplier-disruption/
  Upstream author: Microsoft
  Upstream version: 1.4.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/supplier_disruption',
    "version": '3.4.4',
    "display_name": 'Supplier Disruption Assist',
    "description": 'Get ahead of a supply problem: take a late PO, shipment delay or supplier notice, map the shortage through BOM where-used to the affected products, lines, open orders and at-risk dates, recommend expedite / substitute / reschedule, and draft both the supplier follow-up and the internal escalation brief.',
    "author": 'Microsoft',
    "tags": ['supply_chain', 'procurement', 'shortage', 'po', 'erp', 'mrp'],
    "category": 'general',
    "quality_tier": "frontier",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'cat-agent-skills',
        "source_name": 'CAT Agent Skills',
        "source_url": 'https://microsoft.github.io/cat-agent-skills/',
        "upstream_slug": 'supplier-disruption',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/supplier-disruption/',
        "upstream_version": '1.4.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '10926f0112aa8693',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class SupplierDisruption(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SupplierDisruption'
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
    print(SupplierDisruption().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
