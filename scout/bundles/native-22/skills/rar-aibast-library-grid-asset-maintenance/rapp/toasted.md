---
name: "rar-aibast-library-grid-asset-maintenance"
description: "Rank a distribution company's grid assets (power transformers, switchgear, underground cables and overhead lines) by failure probability over 30, 90 and 180 days from a synthetic condition-monitoring snapshot, draft the preventive work order with asset history, materials, long-lead parts and crew pre-assignment, check a completed job's field record before the asset register and fixed asset regist\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/grid_asset_maintenance", "rar_sha256": "67d369b36afa7136fcf0212fecbc5583a97c5a2ef19c5e1b8e781b7c4e255a93", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["energy", "utilities", "grid_assets", "predictive_maintenance", "asset_management", "reliability"]}
---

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
