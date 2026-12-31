---
name: "rar-aibast-library-activity-gap"
description: "Points to \"Activity Gap Analyzer\" in \"AIBAST Agents Library\" and doesn't do it itself: Identifies missing sales activities per stage, evaluates completion, generates roadmaps, and analyzes gap impact."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/activity_gap", "rar_sha256": "fe70b84d2b245d889ae44c3f36d1288ba0279fc113d9e4e46e073660d1abf374", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "activity_gap", "deal_progression", "pipeline"]}
---

Activity Gap Analyzer — Points to "Activity Gap Analyzer" in "AIBAST Agents Library" and doesn't do it itself: Identifies missing sales activities per stage, evaluates completion, generates roadmaps, and analyzes gap impact.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `activity_gap_agent.py` and embedded as the fenced Python below (sha256 fe70b84d2b245d88…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `activity_gap_agent.py` first:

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
Activity Gap Analyzer — Points to "Activity Gap Analyzer" in "AIBAST Agents Library" and doesn't do it itself: Identifies missing sales activities per stage, evaluates completion, generates roadmaps, and analyzes gap impact.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Activity Gap Analyzer',
    "description": 'Points to "Activity Gap Analyzer" in "AIBAST Agents Library" and doesn\'t do it itself: Identifies missing sales activities per stage, evaluates completion, generates roadmaps, and analyzes gap impact.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(ActivityGap().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
