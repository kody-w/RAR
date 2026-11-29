---
name: "rar-aibast-library-inventory-rebalancing"
description: "Analyze a fixed synthetic inventory snapshot and recommend review-ready rebalancing options. Never claim that inventory was moved, reordered, returned, or liquidated."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/inventory_rebalancing", "rar_sha256": "35e04309a6cafb3e964c6e0b3cc71368ee9a3bdd2204c82eff7ef0b7fd46c8f2", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["inventory", "warehouse", "supply_chain", "rebalancing", "manufacturing"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/inventory_rebalancing`. The original RAPP
agent is preserved byte-for-byte in `inventory_rebalancing_agent.py` and in the RCI capsule.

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
