---
name: "rar-aibast-library-inventory-visibility"
description: "Provide synthetic cross-channel inventory visibility and draft replenishment, transfer, and allocation recommendations for authorized review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/inventory_visibility", "rar_sha256": "6947a99b6f2194b1cf5a5f8481d9337a478f8f5343ddcdeca058fb91ef5c6a4c", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["inventory", "stock_management", "replenishment", "omni_channel", "retail"]}
---

Inventory Visibility Agent — Provide synthetic cross-channel inventory visibility and draft replenishment, transfer, and allocation recommendations for authorized review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/inventory_visibility_stack/inventory_visibility_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `inventory_visibility_agent.py` and embedded as the fenced Python below (sha256 6947a99b6f2194b1…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `inventory_visibility_agent.py` first:

```bash
python3 inventory_visibility_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 inventory_visibility_agent.py   # or on stdin
python3 inventory_visibility_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/inventory_visibility_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/inventory_visibility_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/inventory_visibility/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Inventory Visibility Agent — Provide synthetic cross-channel inventory visibility and draft replenishment, transfer, and allocation recommendations for authorized review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/inventory_visibility_stack/inventory_visibility_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/inventory_visibility',
    "version": '3.1.0',
    "display_name": 'Inventory Visibility Agent',
    "description": 'Provide synthetic cross-channel inventory visibility and draft replenishment, transfer, and allocation recommendations for authorized review.',
    "author": 'AIBAST',
    "tags": ['inventory', 'stock_management', 'replenishment', 'omni_channel', 'retail'],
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
        "upstream_slug": 'inventory-visibility',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/inventory_visibility_stack/inventory_visibility_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '616a76607854d248',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/retail_cpg_stacks/inventory_visibility_stack/inventory_visibility_agent.py'},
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


class InventoryVisibility(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'InventoryVisibility'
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
    print(InventoryVisibility().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
