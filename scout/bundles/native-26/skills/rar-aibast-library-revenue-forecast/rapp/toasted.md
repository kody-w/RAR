---
name: "rar-aibast-library-revenue-forecast"
description: "Quarterly forecasting, scenario analysis, commit vs best-case modeling, and forecast accuracy tracking."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/revenue_forecast", "rar_sha256": "606a5da8eb12a946ebf212bccb555d9b1f5c1fdc75c3a596ff6dcf2224e04896", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "revenue_forecast", "deal_progression", "analytics"]}
---

Revenue Forecast — Quarterly forecasting, scenario analysis, commit vs best-case modeling, and forecast accuracy tracking.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/revenue_forecast_agent.py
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
      "description": "What to apply this capability to.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `revenue_forecast_agent.py` and embedded as the fenced Python below (sha256 606a5da8eb12a946…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `revenue_forecast_agent.py` first:

```bash
python3 revenue_forecast_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 revenue_forecast_agent.py   # or on stdin
python3 revenue_forecast_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/revenue_forecast_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/revenue_forecast_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/revenue_forecast/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Revenue Forecast — Quarterly forecasting, scenario analysis, commit vs best-case modeling, and forecast accuracy tracking.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/revenue_forecast_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/revenue_forecast',
    "version": '3.0.0',
    "display_name": 'Revenue Forecast',
    "description": 'Quarterly forecasting, scenario analysis, commit vs best-case modeling, and forecast accuracy tracking.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'revenue_forecast', 'deal_progression', 'analytics'],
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
        "upstream_slug": 'revenue-forecast',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/revenue_forecast_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '261af213aaebf6fc',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/revenue_forecast_agent.py'},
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class RevenueForecast(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'RevenueForecast'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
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
    print(RevenueForecast().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
