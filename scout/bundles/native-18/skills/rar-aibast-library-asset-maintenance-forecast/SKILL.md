---
name: "rar-aibast-library-asset-maintenance-forecast"
description: "Analyze a synthetic wind-farm telemetry snapshot for turbine risk, failure forecasting, maintenance budgets, and a draft bundled maintenance plan. Use for reliability and maintenance-planning questions only. The agent never creates work orders, schedules crews, or directs field work; a qualified asset owner must approve any action through future authenticated tools."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/asset_maintenance_forecast", "rar_sha256": "f1130f4f61d282a6e36cebe0d27cbb6fbe8d1f01f86fdf9e86f82aed42dab355", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.2.0", "author": "AIBAST", "tags": ["maintenance", "asset_health", "energy", "predictive", "work_orders", "budget", "wind"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/asset_maintenance_forecast`. The original RAPP
agent is preserved byte-for-byte in `asset_maintenance_forecast_agent.py` and in the RCI capsule.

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
