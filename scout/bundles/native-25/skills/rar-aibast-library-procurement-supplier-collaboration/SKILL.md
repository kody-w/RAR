---
name: "rar-aibast-library-procurement-supplier-collaboration"
description: "Run a utility's source-to-pay cycle for network materials from a synthetic snapshot: requisitions from the maintenance plan, capital projects and stock replenishment with the recommended route (framework direct award, mini-competition or open tender) and eligible supplier shortlist, answers to supplier questions from the published RFQ pack, weighted bid scoring with a ranked recommendation, purch\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/procurement_supplier_collaboration", "rar_sha256": "4b16129225f94cc6a657e0663c5a50e24e62ea79793e4d0f7d526b8758462e18", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["procurement", "sourcing", "supplier_collaboration", "bid_evaluation", "three_way_match", "energy", "utilities"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/procurement_supplier_collaboration`. The original RAPP
agent is preserved byte-for-byte in `procurement_supplier_collaboration_agent.py` and in the RCI capsule.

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

Procurement and Supplier Collaboration Agent — Run a utility's source-to-pay cycle for network materials from a synthetic snapshot: requisitions from the maintenance plan, capital projects and stock replenishment with the recommended route (framework direct award, mini-competition or open tender) and eligible supplier shortlist, answers to supplier questions from the published RFQ pack, weighted bid scoring with a ranked recommendation, purch…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/procurement_supplier_collaboration_stack/procurement_supplier_collaboration_agent.py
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
    "constraints": {
      "description": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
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
      "description": "What is being designed.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `procurement_supplier_collaboration_agent.py` and embedded as the fenced Python below (sha256 4b16129225f94cc6…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `procurement_supplier_collaboration_agent.py` first:

```bash
python3 procurement_supplier_collaboration_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 procurement_supplier_collaboration_agent.py   # or on stdin
python3 procurement_supplier_collaboration_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/procurement_supplier_collaboration_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/procurement_supplier_collaboration_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/procurement_supplier_collaboration/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Procurement and Supplier Collaboration Agent — Run a utility's source-to-pay cycle for network materials from a synthetic snapshot: requisitions from the maintenance plan, capital projects and stock replenishment with the recommended route (framework direct award, mini-competition or open tender) and eligible supplier shortlist, answers to supplier questions from the published RFQ pack, weighted bid scoring with a ranked recommendation, purch…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/procurement_supplier_collaboration_stack/procurement_supplier_collaboration_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/procurement_supplier_collaboration',
    "version": '3.0.0',
    "display_name": 'Procurement and Supplier Collaboration Agent',
    "description": "Run a utility's source-to-pay cycle for network materials from a synthetic snapshot: requisitions from the maintenance plan, capital projects and stock replenishment with the recommended route (framework direct award, mini-competition or open tender) and eligible supplier shortlist, answers to supplier questions from the published RFQ pack, weighted bid scoring with a ranked recommendation, purch…",
    "author": 'AIBAST',
    "tags": ['procurement', 'sourcing', 'supplier_collaboration', 'bid_evaluation', 'three_way_match', 'energy', 'utilities'],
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
        "upstream_slug": 'procurement-supplier-collaboration',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/procurement_supplier_collaboration_stack/procurement_supplier_collaboration_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'a20f20c288c88cfc',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/energy_stacks/procurement_supplier_collaboration_stack/procurement_supplier_collaboration_agent.py'},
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 1.0, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['word:plan'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class ProcurementSupplierCollaboration(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ProcurementSupplierCollaboration'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'constraints': {'description': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being designed.', 'type': 'string'}},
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
    print(ProcurementSupplierCollaboration().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
