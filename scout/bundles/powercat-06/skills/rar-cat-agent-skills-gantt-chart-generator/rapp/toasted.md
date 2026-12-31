---
name: "rar-cat-agent-skills-gantt-chart-generator"
description: "Points to \"Gantt Chart Builder\" in \"CAT Agent Skills\" and doesn't do it itself: Generate clean, consistently-styled matplotlib Gantt charts from a schedule CSV or DataFrame \u2014 with group colours, completion overlays, and a today line."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/gantt_chart_generator", "rar_sha256": "8a05e7a01d1f1b73dfc8d3014308df7d625c95eab272fe5c67be5a33d4b082c8", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Nazish Qasim", "tags": ["gantt", "timeline", "project_management", "matplotlib", "charts", "scripts"]}
---

Gantt Chart Builder — Points to "Gantt Chart Builder" in "CAT Agent Skills" and doesn't do it itself: Generate clean, consistently-styled matplotlib Gantt charts from a schedule CSV or DataFrame — with group colours, completion overlays, and a today line.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `gantt_chart_generator_agent.py` and embedded as the fenced Python below (sha256 8a05e7a01d1f1b73…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `gantt_chart_generator_agent.py` first:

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
Gantt Chart Builder — Points to "Gantt Chart Builder" in "CAT Agent Skills" and doesn't do it itself: Generate clean, consistently-styled matplotlib Gantt charts from a schedule CSV or DataFrame — with group colours, completion overlays, and a today line.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Gantt Chart Builder',
    "description": 'Points to "Gantt Chart Builder" in "CAT Agent Skills" and doesn\'t do it itself: Generate clean, consistently-styled matplotlib Gantt charts from a schedule CSV or DataFrame — with group colours, completion overlays, and a today line.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(GanttChartGenerator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
