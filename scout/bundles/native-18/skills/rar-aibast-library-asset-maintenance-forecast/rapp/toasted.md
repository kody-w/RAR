---
name: "rar-aibast-library-asset-maintenance-forecast"
description: "Points to \"Asset Maintenance Forecast Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Analyze a synthetic wind-farm telemetry snapshot for turbine risk, failure forecasting, maintenance budgets, and a draft bundled maintenance plan. Use for reliability and maintenance-planning questions only. The agent never creates work orders, schedules crews, or directs field work; a qualified asset owner must approve any action through future authenticated tools."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/asset_maintenance_forecast", "rar_sha256": "e2ff480cf241b8d978699be79bcf22fa1ea0ba147d8ee91357f15ec628fdf1ee", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.2.1", "author": "AIBAST", "tags": ["maintenance", "asset_health", "energy", "predictive", "work_orders", "budget", "wind"]}
---

Asset Maintenance Forecast Agent — Points to "Asset Maintenance Forecast Agent" in "AIBAST Agents Library" and doesn't do it itself: Analyze a synthetic wind-farm telemetry snapshot for turbine risk, failure forecasting, maintenance budgets, and a draft bundled maintenance plan. Use for reliability and maintenance-planning questions only. The agent never creates work orders, schedules crews, or directs field work; a qualified asset owner must approve any action through future authenticated tools.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `asset_maintenance_forecast_agent.py` and embedded as the fenced Python below (sha256 e2ff480cf241b8d9…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `asset_maintenance_forecast_agent.py` first:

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
Asset Maintenance Forecast Agent — Points to "Asset Maintenance Forecast Agent" in "AIBAST Agents Library" and doesn't do it itself: Analyze a synthetic wind-farm telemetry snapshot for turbine risk, failure forecasting, maintenance budgets, and a draft bundled maintenance plan. Use for reliability and maintenance-planning questions only. The agent never creates work orders, schedules crews, or directs field work; a qualified asset owner must approve any action through future authenticated tools.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.2.1',
    "display_name": 'Asset Maintenance Forecast Agent',
    "description": 'Points to "Asset Maintenance Forecast Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Analyze a synthetic wind-farm telemetry snapshot for turbine risk, failure forecasting, maintenance budgets, and a draft bundled maintenance plan. Use for reliability and maintenance-planning questions only. The agent never creates work orders, schedules crews, or directs field work; a qualified asset owner must approve any action through future authenticated tools.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(AssetMaintenanceForecast().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
