---
name: "rar-aibast-library-activity-gap"
description: "Identifies missing sales activities per stage, evaluates completion, generates roadmaps, and analyzes gap impact."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/activity_gap", "rar_sha256": "4cd19126dcff50f1202d446882d983898373ad41c2c95283108872aefc330f91", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "activity_gap", "deal_progression", "pipeline"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/activity_gap`. The original RAPP
agent is preserved byte-for-byte in `activity_gap_agent.py` and in the RCI capsule.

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
