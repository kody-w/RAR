---
name: "rar-aibast-library-revenue-forecast"
description: "Quarterly forecasting, scenario analysis, commit vs best-case modeling, and forecast accuracy tracking."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/revenue_forecast", "rar_sha256": "606a5da8eb12a946ebf212bccb555d9b1f5c1fdc75c3a596ff6dcf2224e04896", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "revenue_forecast", "deal_progression", "analytics"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/revenue_forecast`. The original RAPP
agent is preserved byte-for-byte in `revenue_forecast_agent.py` and in the RCI capsule.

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
