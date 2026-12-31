---
name: "rar-aibast-library-grid-asset-maintenance"
description: "Points to \"Predictive Asset Maintenance Intelligence Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Rank a distribution company's grid assets (power transformers, switchgear, underground cables and overhead lines) by failure probability over 30, 90 and 180 days from a synthetic condition-monitoring snapshot, draft the preventive work order with asset history, materials, long-lead parts and crew pre-assignment, check a completed job's field record before the asset register and fixed asset regist\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/grid_asset_maintenance", "rar_sha256": "8875bf426e7ec789c35a3dfaaa1e6659ef844fb4149d436b9e553e6879a915b2", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["energy", "utilities", "grid_assets", "predictive_maintenance", "asset_management", "reliability"]}
---

Predictive Asset Maintenance Intelligence Agent — Points to "Predictive Asset Maintenance Intelligence Agent" in "AIBAST Agents Library" and doesn't do it itself: Rank a distribution company's grid assets (power transformers, switchgear, underground cables and overhead lines) by failure probability over 30, 90 and 180 days from a synthetic condition-monitoring snapshot, draft the preventive work order with asset history, materials, long-lead parts and crew pre-assignment, check a completed job's field record before the asset register and fixed asset regist…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `grid_asset_maintenance_agent.py` and embedded as the fenced Python below (sha256 8875bf426e7ec789…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `grid_asset_maintenance_agent.py` first:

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
Predictive Asset Maintenance Intelligence Agent — Points to "Predictive Asset Maintenance Intelligence Agent" in "AIBAST Agents Library" and doesn't do it itself: Rank a distribution company's grid assets (power transformers, switchgear, underground cables and overhead lines) by failure probability over 30, 90 and 180 days from a synthetic condition-monitoring snapshot, draft the preventive work order with asset history, materials, long-lead parts and crew pre-assignment, check a completed job's field record before the asset register and fixed asset regist…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Predictive Asset Maintenance Intelligence Agent',
    "description": 'Points to "Predictive Asset Maintenance Intelligence Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Rank a distribution company\'s grid assets (power transformers, switchgear, underground cables and overhead lines) by failure probability over 30, 90 and 180 days from a synthetic condition-monitoring snapshot, draft the preventive work order with asset history, materials, long-lead parts and crew pre-assignment, check a completed job\'s field record before the asset register and fixed asset regist…',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(GridAssetMaintenance().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
