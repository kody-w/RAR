---
name: "rar-aibast-library-activity-gap"
description: "Identifies missing sales activities per stage, evaluates completion, generates roadmaps, and analyzes gap impact."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/activity_gap", "rar_sha256": "4cd19126dcff50f1202d446882d983898373ad41c2c95283108872aefc330f91", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "activity_gap", "deal_progression", "pipeline"]}
---

Activity Gap Analyzer — Identifies missing sales activities per stage, evaluates completion, generates roadmaps, and analyzes gap impact.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/activity_gap_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `activity_gap_agent.py` and embedded as the fenced Python below (sha256 4cd19126dcff50f1…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `activity_gap_agent.py` first:

```bash
python3 activity_gap_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 activity_gap_agent.py   # or on stdin
python3 activity_gap_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/activity_gap_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/activity_gap_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/activity_gap/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Activity Gap Analyzer — Identifies missing sales activities per stage, evaluates completion, generates roadmaps, and analyzes gap impact.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/activity_gap_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/activity_gap',
    "version": '3.0.0',
    "display_name": 'Activity Gap Analyzer',
    "description": 'Identifies missing sales activities per stage, evaluates completion, generates roadmaps, and analyzes gap impact.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'activity_gap', 'deal_progression', 'pipeline'],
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
        "upstream_slug": 'activity-gap',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/activity_gap_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'a1c2d3471dfb80b9',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/activity_gap_agent.py'},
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


class ActivityGap(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ActivityGap'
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
    print(ActivityGap().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
