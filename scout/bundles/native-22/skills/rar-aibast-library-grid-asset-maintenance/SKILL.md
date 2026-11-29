---
name: "rar-aibast-library-grid-asset-maintenance"
description: "Rank a distribution company's grid assets (power transformers, switchgear, underground cables and overhead lines) by failure probability over 30, 90 and 180 days from a synthetic condition-monitoring snapshot, draft the preventive work order with asset history, materials, long-lead parts and crew pre-assignment, check a completed job's field record before the asset register and fixed asset regist\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/grid_asset_maintenance", "rar_sha256": "67d369b36afa7136fcf0212fecbc5583a97c5a2ef19c5e1b8e781b7c4e255a93", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["energy", "utilities", "grid_assets", "predictive_maintenance", "asset_management", "reliability"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/grid_asset_maintenance`. The original RAPP
agent is preserved byte-for-byte in `grid_asset_maintenance_agent.py` and in the RCI capsule.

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

Predictive Asset Maintenance Intelligence Agent — Rank a distribution company's grid assets (power transformers, switchgear, underground cables and overhead lines) by failure probability over 30, 90 and 180 days from a synthetic condition-monitoring snapshot, draft the preventive work order with asset history, materials, long-lead parts and crew pre-assignment, check a completed job's field record before the asset register and fixed asset regist…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/grid_asset_maintenance_stack/grid_asset_maintenance_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `grid_asset_maintenance_agent.py` and embedded as the fenced Python below (sha256 67d369b36afa7136…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `grid_asset_maintenance_agent.py` first:

```bash
python3 grid_asset_maintenance_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 grid_asset_maintenance_agent.py   # or on stdin
python3 grid_asset_maintenance_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/grid_asset_maintenance_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/grid_asset_maintenance_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/grid_asset_maintenance/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Predictive Asset Maintenance Intelligence Agent — Rank a distribution company's grid assets (power transformers, switchgear, underground cables and overhead lines) by failure probability over 30, 90 and 180 days from a synthetic condition-monitoring snapshot, draft the preventive work order with asset history, materials, long-lead parts and crew pre-assignment, check a completed job's field record before the asset register and fixed asset regist…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/grid_asset_maintenance_stack/grid_asset_maintenance_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/grid_asset_maintenance',
    "version": '3.0.0',
    "display_name": 'Predictive Asset Maintenance Intelligence Agent',
    "description": "Rank a distribution company's grid assets (power transformers, switchgear, underground cables and overhead lines) by failure probability over 30, 90 and 180 days from a synthetic condition-monitoring snapshot, draft the preventive work order with asset history, materials, long-lead parts and crew pre-assignment, check a completed job's field record before the asset register and fixed asset regist…",
    "author": 'AIBAST',
    "tags": ['energy', 'utilities', 'grid_assets', 'predictive_maintenance', 'asset_management', 'reliability'],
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
        "upstream_slug": 'grid-asset-maintenance',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/grid_asset_maintenance_stack/grid_asset_maintenance_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'c68f48b3f30aa572',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/energy_stacks/grid_asset_maintenance_stack/grid_asset_maintenance_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.333, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:check'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class GridAssetMaintenance(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'GridAssetMaintenance'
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
    print(GridAssetMaintenance().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
