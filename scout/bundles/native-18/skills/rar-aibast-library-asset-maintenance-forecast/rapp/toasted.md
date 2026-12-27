---
name: "rar-aibast-library-asset-maintenance-forecast"
description: "Analyze a synthetic wind-farm telemetry snapshot for turbine risk, failure forecasting, maintenance budgets, and a draft bundled maintenance plan. Use for reliability and maintenance-planning questions only. The agent never creates work orders, schedules crews, or directs field work; a qualified asset owner must approve any action through future authenticated tools."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/asset_maintenance_forecast", "rar_sha256": "f1130f4f61d282a6e36cebe0d27cbb6fbe8d1f01f86fdf9e86f82aed42dab355", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.2.0", "author": "AIBAST", "tags": ["maintenance", "asset_health", "energy", "predictive", "work_orders", "budget", "wind"]}
---

Asset Maintenance Forecast Agent — Analyze a synthetic wind-farm telemetry snapshot for turbine risk, failure forecasting, maintenance budgets, and a draft bundled maintenance plan. Use for reliability and maintenance-planning questions only. The agent never creates work orders, schedules crews, or directs field work; a qualified asset owner must approve any action through future authenticated tools.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/asset_maintenance_forecast_stack/asset_maintenance_forecast_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `asset_maintenance_forecast_agent.py` and embedded as the fenced Python below (sha256 f1130f4f61d282a6…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `asset_maintenance_forecast_agent.py` first:

```bash
python3 asset_maintenance_forecast_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 asset_maintenance_forecast_agent.py   # or on stdin
python3 asset_maintenance_forecast_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/asset_maintenance_forecast_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/asset_maintenance_forecast_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/asset_maintenance_forecast/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Asset Maintenance Forecast Agent — Analyze a synthetic wind-farm telemetry snapshot for turbine risk, failure forecasting, maintenance budgets, and a draft bundled maintenance plan. Use for reliability and maintenance-planning questions only. The agent never creates work orders, schedules crews, or directs field work; a qualified asset owner must approve any action through future authenticated tools.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/asset_maintenance_forecast_stack/asset_maintenance_forecast_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/asset_maintenance_forecast',
    "version": '3.2.0',
    "display_name": 'Asset Maintenance Forecast Agent',
    "description": 'Analyze a synthetic wind-farm telemetry snapshot for turbine risk, failure forecasting, maintenance budgets, and a draft bundled maintenance plan. Use for reliability and maintenance-planning questions only. The agent never creates work orders, schedules crews, or directs field work; a qualified asset owner must approve any action through future authenticated tools.',
    "author": 'AIBAST',
    "tags": ['maintenance', 'asset_health', 'energy', 'predictive', 'work_orders', 'budget', 'wind'],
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
        "upstream_slug": 'asset-maintenance-forecast',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/asset_maintenance_forecast_stack/asset_maintenance_forecast_agent.py',
        "upstream_version": '1.2.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '3a026f36a4d13552',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/energy_stacks/asset_maintenance_forecast_stack/asset_maintenance_forecast_agent.py'},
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.25, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class AssetMaintenanceForecast(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AssetMaintenanceForecast'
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
    print(AssetMaintenanceForecast().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
