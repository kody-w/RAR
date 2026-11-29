---
name: "rar-aibast-library-inventory-visibility"
description: "Provide synthetic cross-channel inventory visibility and draft replenishment, transfer, and allocation recommendations for authorized review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/inventory_visibility", "rar_sha256": "6947a99b6f2194b1cf5a5f8481d9337a478f8f5343ddcdeca058fb91ef5c6a4c", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["inventory", "stock_management", "replenishment", "omni_channel", "retail"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/inventory_visibility`. The original RAPP
agent is preserved byte-for-byte in `inventory_visibility_agent.py` and in the RCI capsule.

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
