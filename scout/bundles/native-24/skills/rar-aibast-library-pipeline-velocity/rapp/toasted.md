---
name: "rar-aibast-library-pipeline-velocity"
description: "Points to \"Pipeline Velocity\" in \"AIBAST Agents Library\" and doesn't do it itself: Velocity dashboard, stage analysis, bottleneck detection, and acceleration planning for the sales pipeline."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/pipeline_velocity", "rar_sha256": "80926d52bb7e96b495c8dbdf07d6649880e39dd0bbb24b4063c72c00ae3af085", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "pipeline_velocity", "deal_progression", "analytics"]}
---

Pipeline Velocity — Points to "Pipeline Velocity" in "AIBAST Agents Library" and doesn't do it itself: Velocity dashboard, stage analysis, bottleneck detection, and acceleration planning for the sales pipeline.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/pipeline_velocity_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `pipeline_velocity_agent.py` and embedded as the fenced Python below (sha256 80926d52bb7e96b4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `pipeline_velocity_agent.py` first:

```bash
python3 pipeline_velocity_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 pipeline_velocity_agent.py   # or on stdin
python3 pipeline_velocity_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/pipeline_velocity_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/pipeline_velocity_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/pipeline_velocity/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Pipeline Velocity — Points to "Pipeline Velocity" in "AIBAST Agents Library" and doesn't do it itself: Velocity dashboard, stage analysis, bottleneck detection, and acceleration planning for the sales pipeline.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/pipeline_velocity_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/pipeline_velocity',
    "version": '3.0.1',
    "display_name": 'Pipeline Velocity',
    "description": 'Points to "Pipeline Velocity" in "AIBAST Agents Library" and doesn\'t do it itself: Velocity dashboard, stage analysis, bottleneck detection, and acceleration planning for the sales pipeline.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'pipeline_velocity', 'deal_progression', 'analytics'],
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
        "upstream_slug": 'pipeline-velocity',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/pipeline_velocity_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '255a66012d7dded6',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/pipeline_velocity_agent.py'},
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['word:pipeline'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class PipelineVelocity(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PipelineVelocity'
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
    print(PipelineVelocity().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
