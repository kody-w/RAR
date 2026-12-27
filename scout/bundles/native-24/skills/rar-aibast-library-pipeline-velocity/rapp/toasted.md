---
name: "rar-aibast-library-pipeline-velocity"
description: "Velocity dashboard, stage analysis, bottleneck detection, and acceleration planning for the sales pipeline."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/pipeline_velocity", "rar_sha256": "a7769219dbeafadbaf2aebe683e16551eb2fb563b3974d592911889952b71f7e", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "pipeline_velocity", "deal_progression", "analytics"]}
---

Pipeline Velocity — Velocity dashboard, stage analysis, bottleneck detection, and acceleration planning for the sales pipeline.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `pipeline_velocity_agent.py` and embedded as the fenced Python below (sha256 a7769219dbeafadb…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `pipeline_velocity_agent.py` first:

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
Pipeline Velocity — Velocity dashboard, stage analysis, bottleneck detection, and acceleration planning for the sales pipeline.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.0',
    "display_name": 'Pipeline Velocity',
    "description": 'Velocity dashboard, stage analysis, bottleneck detection, and acceleration planning for the sales pipeline.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(PipelineVelocity().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
