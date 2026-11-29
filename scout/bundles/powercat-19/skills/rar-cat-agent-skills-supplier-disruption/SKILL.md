---
name: "rar-cat-agent-skills-supplier-disruption"
description: "Get ahead of a supply problem: take a late PO, shipment delay or supplier notice, map the shortage through BOM where-used to the affected products, lines, open orders and at-risk dates, recommend expedite / substitute / reschedule, and draft both the supplier follow-up and the internal escalation brief."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/supplier_disruption", "rar_sha256": "ce1a0c957ba5c52907213eb24b35cf9eb59e1fe0ba0db5238a2bc4b25e003e1e", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.4.3", "author": "Microsoft", "tags": ["supply_chain", "procurement", "shortage", "po", "erp", "mrp"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#supplier-disruption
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `supplier_disruption_agent.py` and embedded as the fenced Python below (sha256 ce1a0c957ba5c529…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `supplier_disruption_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#supplier-disruption
  Upstream author: Microsoft
  Upstream version: 1.4.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/supplier_disruption',
    "version": '3.4.3',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#supplier-disruption',
        "upstream_version": '1.4.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '6619096cdb58492e',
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
