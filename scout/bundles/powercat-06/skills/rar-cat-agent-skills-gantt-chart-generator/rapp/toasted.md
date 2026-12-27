---
name: "rar-cat-agent-skills-gantt-chart-generator"
description: "Generate clean, consistently-styled matplotlib Gantt charts from a schedule CSV or DataFrame \u2014 with group colours, completion overlays, and a today line."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/gantt_chart_generator", "rar_sha256": "d17de576e4d1792dbca5ff0d351355942ede22b41b601c2fd283a7148034d69a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Nazish Qasim", "tags": ["gantt", "timeline", "project_management", "matplotlib", "charts", "scripts"]}
---

Gantt Chart Builder — Generate clean, consistently-styled matplotlib Gantt charts from a schedule CSV or DataFrame — with group colours, completion overlays, and a today line.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/gantt-chart-generator/
  Upstream author: Nazish Qasim
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `gantt_chart_generator_agent.py` and embedded as the fenced Python below (sha256 d17de576e4d1792d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `gantt_chart_generator_agent.py` first:

```bash
python3 gantt_chart_generator_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 gantt_chart_generator_agent.py   # or on stdin
python3 gantt_chart_generator_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/gantt_chart_generator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/gantt_chart_generator_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/gantt_chart_generator/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Gantt Chart Builder — Generate clean, consistently-styled matplotlib Gantt charts from a schedule CSV or DataFrame — with group colours, completion overlays, and a today line.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/gantt-chart-generator/
  Upstream author: Nazish Qasim
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/gantt_chart_generator',
    "version": '3.0.3',
    "display_name": 'Gantt Chart Builder',
    "description": 'Generate clean, consistently-styled matplotlib Gantt charts from a schedule CSV or DataFrame — with group colours, completion overlays, and a today line.',
    "author": 'Nazish Qasim',
    "tags": ['gantt', 'timeline', 'project_management', 'matplotlib', 'charts', 'scripts'],
    "category": 'devtools',
    "quality_tier": "frontier",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'cat-agent-skills',
        "source_name": 'CAT Agent Skills',
        "source_url": 'https://microsoft.github.io/cat-agent-skills/',
        "upstream_slug": 'gantt-chart-generator',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/gantt-chart-generator/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'a4e9ad2d777e73cd',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 0.75, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:scripts', 'word:schedule'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class GanttChartGenerator(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'GanttChartGenerator'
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
    print(GanttChartGenerator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
