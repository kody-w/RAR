---
name: "rar-aibast-library-inventory-rebalancing"
description: "Analyze a fixed synthetic inventory snapshot and recommend review-ready rebalancing options. Never claim that inventory was moved, reordered, returned, or liquidated."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/inventory_rebalancing", "rar_sha256": "35e04309a6cafb3e964c6e0b3cc71368ee9a3bdd2204c82eff7ef0b7fd46c8f2", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["inventory", "warehouse", "supply_chain", "rebalancing", "manufacturing"]}
---

Inventory Rebalancing Agent — Analyze a fixed synthetic inventory snapshot and recommend review-ready rebalancing options. Never claim that inventory was moved, reordered, returned, or liquidated.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/inventory_rebalancing_stack/inventory_rebalancing_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `inventory_rebalancing_agent.py` and embedded as the fenced Python below (sha256 35e04309a6cafb3e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `inventory_rebalancing_agent.py` first:

```bash
python3 inventory_rebalancing_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 inventory_rebalancing_agent.py   # or on stdin
python3 inventory_rebalancing_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/inventory_rebalancing_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/inventory_rebalancing_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/inventory_rebalancing/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Inventory Rebalancing Agent — Analyze a fixed synthetic inventory snapshot and recommend review-ready rebalancing options. Never claim that inventory was moved, reordered, returned, or liquidated.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/inventory_rebalancing_stack/inventory_rebalancing_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/inventory_rebalancing',
    "version": '3.0.0',
    "display_name": 'Inventory Rebalancing Agent',
    "description": 'Analyze a fixed synthetic inventory snapshot and recommend review-ready rebalancing options. Never claim that inventory was moved, reordered, returned, or liquidated.',
    "author": 'AIBAST',
    "tags": ['inventory', 'warehouse', 'supply_chain', 'rebalancing', 'manufacturing'],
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
        "upstream_slug": 'inventory-rebalancing',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/inventory_rebalancing_stack/inventory_rebalancing_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'e5f1b27f34111862',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/manufacturing_stacks/inventory_rebalancing_stack/inventory_rebalancing_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class InventoryRebalancing(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'InventoryRebalancing'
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
    print(InventoryRebalancing().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
