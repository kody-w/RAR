---
name: "rar-cat-agent-skills-supplier-disruption"
description: "Get ahead of a supply problem: take a late PO, shipment delay or supplier notice, map the shortage through BOM where-used to the affected products, lines, open orders and at-risk dates, recommend expedite / substitute / reschedule, and draft both the supplier follow-up and the internal escalation brief."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/supplier_disruption", "rar_sha256": "ba3e333ec62c23f0fbc504c1f406ea49eea8b13656fbb29892a49c0c27842788", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.4.4", "author": "Microsoft", "tags": ["supply_chain", "procurement", "shortage", "po", "erp", "mrp"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/supplier_disruption`. The original RAPP
agent is preserved byte-for-byte in `supplier_disruption_agent.py` and in the RCI capsule.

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
