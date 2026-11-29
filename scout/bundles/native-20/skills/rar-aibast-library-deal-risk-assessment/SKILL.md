---
name: "rar-aibast-library-deal-risk-assessment"
description: "Multi-factor risk scoring, risk matrices, mitigation planning, and risk trend tracking for pipeline deals."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/deal_risk_assessment", "rar_sha256": "b0222cc952033bee9bffb14dd609442ce0475b95cc2c452902e21dd7552c6b6a", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "risk_assessment", "deal_progression", "pipeline"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/deal_risk_assessment`. The original RAPP
agent is preserved byte-for-byte in `deal_risk_assessment_agent.py` and in the RCI capsule.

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

Deal Risk Assessment — Multi-factor risk scoring, risk matrices, mitigation planning, and risk trend tracking for pipeline deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_risk_assessment_agent.py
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
      "description": "The process to automate.",
      "type": "string"
    },
    "trigger": {
      "description": "Optional. What starts it \u2014 schedule, event or manual.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deal_risk_assessment_agent.py` and embedded as the fenced Python below (sha256 b0222cc952033bee…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deal_risk_assessment_agent.py` first:

```bash
python3 deal_risk_assessment_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 deal_risk_assessment_agent.py   # or on stdin
python3 deal_risk_assessment_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/deal_risk_assessment_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/deal_risk_assessment_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/deal_risk_assessment/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Deal Risk Assessment — Multi-factor risk scoring, risk matrices, mitigation planning, and risk trend tracking for pipeline deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_risk_assessment_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/deal_risk_assessment',
    "version": '3.0.0',
    "display_name": 'Deal Risk Assessment',
    "description": 'Multi-factor risk scoring, risk matrices, mitigation planning, and risk trend tracking for pipeline deals.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'risk_assessment', 'deal_progression', 'pipeline'],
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
        "upstream_slug": 'deal-risk-assessment',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_risk_assessment_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'bb65a4b35b0f42bc',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_risk_assessment_agent.py'},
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:pipeline', 'word:pipeline'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class DealRiskAssessment(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DealRiskAssessment'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The process to automate.', 'type': 'string'}, 'trigger': {'description': 'Optional. What starts it — schedule, event or manual.', 'type': 'string'}},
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
    print(DealRiskAssessment().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
