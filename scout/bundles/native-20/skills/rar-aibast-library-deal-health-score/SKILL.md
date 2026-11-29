---
name: "rar-aibast-library-deal-health-score"
description: "Calculates deal health scores, trend analysis, benchmark comparison, and health alerts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/deal_health_score", "rar_sha256": "0647c1d23be8f0583dac2cfb06d4184b52a6f990f23da104e0d5f739169807cf", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "deal_health", "scoring", "pipeline"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/deal_health_score`. The original RAPP
agent is preserved byte-for-byte in `deal_health_score_agent.py` and in the RCI capsule.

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
