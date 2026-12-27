---
name: "rar-aibast-library-deal-tracking"
description: "Tracks pipeline, deal movement, stage velocity, and forecast accuracy for enterprise sales."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/deal_tracking", "rar_sha256": "611ea305e02428024a7df722afe0f9bf543c34b680b8d6cdc136c4ecb97ca147", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "deal_tracking", "pipeline", "forecasting"]}
---

Deal Tracking — Tracks pipeline, deal movement, stage velocity, and forecast accuracy for enterprise sales.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/deal_tracking_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deal_tracking_agent.py` and embedded as the fenced Python below (sha256 611ea305e0242802…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deal_tracking_agent.py` first:

```bash
python3 deal_tracking_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 deal_tracking_agent.py   # or on stdin
python3 deal_tracking_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/deal_tracking_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/deal_tracking_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/deal_tracking/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Deal Tracking — Tracks pipeline, deal movement, stage velocity, and forecast accuracy for enterprise sales.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/deal_tracking_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/deal_tracking',
    "version": '3.0.0',
    "display_name": 'Deal Tracking',
    "description": 'Tracks pipeline, deal movement, stage velocity, and forecast accuracy for enterprise sales.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'deal_tracking', 'pipeline', 'forecasting'],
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
        "upstream_slug": 'deal-tracking',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/deal_tracking_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '48e3978f77966507',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/deal_tracking_agent.py'},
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


class DealTracking(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DealTracking'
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
    print(DealTracking().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
