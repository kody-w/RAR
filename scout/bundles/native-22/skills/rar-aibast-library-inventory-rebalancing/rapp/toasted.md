---
name: "rar-aibast-library-inventory-rebalancing"
description: "Points to \"Inventory Rebalancing Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Analyze a fixed synthetic inventory snapshot and recommend review-ready rebalancing options. Never claim that inventory was moved, reordered, returned, or liquidated."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/inventory_rebalancing", "rar_sha256": "e8e47c737f885d0433dd3a23c6826b2255f56a308ec87884ec15df41b287b24f", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["inventory", "warehouse", "supply_chain", "rebalancing", "manufacturing"]}
---

Inventory Rebalancing Agent — Points to "Inventory Rebalancing Agent" in "AIBAST Agents Library" and doesn't do it itself: Analyze a fixed synthetic inventory snapshot and recommend review-ready rebalancing options. Never claim that inventory was moved, reordered, returned, or liquidated.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `inventory_rebalancing_agent.py` and embedded as the fenced Python below (sha256 e8e47c737f885d04…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `inventory_rebalancing_agent.py` first:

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
Inventory Rebalancing Agent — Points to "Inventory Rebalancing Agent" in "AIBAST Agents Library" and doesn't do it itself: Analyze a fixed synthetic inventory snapshot and recommend review-ready rebalancing options. Never claim that inventory was moved, reordered, returned, or liquidated.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Inventory Rebalancing Agent',
    "description": 'Points to "Inventory Rebalancing Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Analyze a fixed synthetic inventory snapshot and recommend review-ready rebalancing options. Never claim that inventory was moved, reordered, returned, or liquidated.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(InventoryRebalancing().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
