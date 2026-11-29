---
name: "rar-aibast-library-pipeline-velocity"
description: "Velocity dashboard, stage analysis, bottleneck detection, and acceleration planning for the sales pipeline."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/pipeline_velocity", "rar_sha256": "a7769219dbeafadbaf2aebe683e16551eb2fb563b3974d592911889952b71f7e", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "pipeline_velocity", "deal_progression", "analytics"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/pipeline_velocity`. The original RAPP
agent is preserved byte-for-byte in `pipeline_velocity_agent.py` and in the RCI capsule.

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
