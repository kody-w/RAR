---
name: "rar-aibast-library-deal-health-score"
description: "Calculates deal health scores, trend analysis, benchmark comparison, and health alerts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/deal_health_score", "rar_sha256": "0647c1d23be8f0583dac2cfb06d4184b52a6f990f23da104e0d5f739169807cf", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "deal_health", "scoring", "pipeline"]}
---

Deal Health Score — Calculates deal health scores, trend analysis, benchmark comparison, and health alerts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_health_score_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deal_health_score_agent.py` and embedded as the fenced Python below (sha256 0647c1d23be8f058…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deal_health_score_agent.py` first:

```bash
python3 deal_health_score_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 deal_health_score_agent.py   # or on stdin
python3 deal_health_score_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/deal_health_score_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/deal_health_score_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/deal_health_score/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Deal Health Score — Calculates deal health scores, trend analysis, benchmark comparison, and health alerts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_health_score_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/deal_health_score',
    "version": '3.0.0',
    "display_name": 'Deal Health Score',
    "description": 'Calculates deal health scores, trend analysis, benchmark comparison, and health alerts.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'deal_health', 'scoring', 'pipeline'],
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
        "upstream_slug": 'deal-health-score',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_health_score_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '1221992be67da0bf',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_health_score_agent.py'},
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:pipeline'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class DealHealthScore(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DealHealthScore'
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
    print(DealHealthScore().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
