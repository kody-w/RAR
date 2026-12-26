---
name: "rar-cat-agent-skills-gantt-chart-generator"
description: "Generate clean, consistently-styled matplotlib Gantt charts from a schedule CSV or DataFrame \u2014 with group colours, completion overlays, and a today line."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/gantt_chart_generator", "rar_sha256": "d17de576e4d1792dbca5ff0d351355942ede22b41b601c2fd283a7148034d69a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Nazish Qasim", "tags": ["gantt", "timeline", "project_management", "matplotlib", "charts", "scripts"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/gantt_chart_generator`. The original RAPP
agent is preserved byte-for-byte in `gantt_chart_generator_agent.py` and in the RCI capsule.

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

<!-- rci-capsule:v1:H4sIAAAAAAAC/816abObyJrmX2FOfyhXYx/2Re64EYM2QCAJAQKh8g0X+76DBFTXf59ER+e4qm/d2z0R82Fkh82S+eS7Pu+bSv32YvddVDYvX18O9hS3EXSy2zh/+fzi+a3bxFUXlwV4yfuF39idD7mZbxefIbcs2rjt/KLLxi9tN2a+B+V2V2Vll8UOxNtF10FuZDddCwVNmUM21LqR7/WZD600AyobaG139raxcx/61uMoRkL3uIugsCn7CsBnZd+08zp5lfmzEFB585vMHsFDu/AAXld69ghlceG/AnH9wZ5Hti9ff/n755cYXL98/e3Fzey2ncWf5VnN4jwVARp/fsnsIgQvqxFYoAD3ld8EZZODR54fQM+7T62fBZ+hf//39G43Yfvz128F9Px8e5n/qH0BdZEP5LGBQTzItSvbibO4G18hLrsDiaHG7/qmaGcjdE1chK9vM38glRX0t/ndp7dFXkO/+/TtpaxmUYHu315+ni327aXp5+vXGaX69PNrVt795tPPP3Da3kl8t5vBgNSv35/3T1gw8MfQOIC+a8pm9Vyr8d248gH4H/SbP2+iP+GeJvn+NvhTWX2G/hp51udvQN63IHIA7l/DAhuAmS+vSRkXn55rNMDRhV24/qef/xksiCQ3zUD8/Y9wf3kDjnzbA9Z6muTnzw/3/R2Cn7p9YP7zZSsQMP83moDh78t9GOqfYT88+1+g59huP3z5l3B/NQH+G/TLP9XtX034DAXfXtZ+FoNMs53M/wr99giRX37yfjz86e+/A+j/FkYD+es+EL7ndhEHftt9//7LT+3j8U9//+WnvgJR7Nv5977J/grzr+z6WOdPFnyO+vTnuWD9c5EW5R2wxnsOQb+V1f9qfn+FDDuLvR/P26/QHzNx/sDQrMT7om8m+EM2tkDWP9jx55ffAeEUQJvefbwG/PFv/wbtY7cp2zLoIM0t+w4CDu7i3J+F16O4hcDfmTUaH9i1jYFhn+NA/M8efjBeAP36v127+2KHgGi/tGmcZS0Szlz2/cGt38N3Nvv1FdIBWtnEYVzYGaRyivKteMybV6oav/WbG2AnZ+z8LyCJv8wXUFxAv/4l3vfH1Ndq/PXBtvEbxakrcaa3FrD466yIGfnFU2zXLiB/8N0eoGalC0QIYkDHn4GCbZndAD3OSj9UgLwYEAhYZHxgA8N8ncF+/fVXx26jb8UbHxPQW/1pETDgQxzoyxegS5DFYdR9K3w3KqGffvv9J+g/oX816wE+r6GAcvA0O5Bwpx0PEEijPgfDgEeADwFHPMz+2+9PiwIYYBIIOCkOYv9tMgjD1PfezasJ3BecoiHHB2YFJs2rsukAyUNx9wqJAfQhL1h0fjWXgahsO8jzK7/w/MIdAaoN1PmwZFF2UAtirQ3Gz1Df+o9Vf3Ua+yFiPjur+xXarxRQdMoM/DOL+RgEJpdFDMz/4fy35wCk+amFlu8Qr9BhDjyoshu7ihr7uUZgv/kFFJv36QDchgr//q2Yi6o/m+qRBW/meQRM7D5d+mX2+VyzQcp77fvaz6ACwac/SmTzrWifEW43syvcubSPUNjH3sz7//EMqTYq+8x72A9IOiM9veA9vfKIwbdW41HboWUfZ4Dj3xuK/7+blll4jufVDc/pmzW0Oeiq9WZUIOcsJPTWmoFGAgKR9ZZAP5qLdwJ559FvBdChsZvxP95GPlzxHPPGTX0D9FU59YEP4gAYasZ9hOkcdk0zB7j9rXgnbCA09GAnoAjIaRDzc6i9Lzi/fZc0Aok73/8o3g+3Nt6sNghFqOqdDIRJ4PueY7spkKqZU+1pRBCz/px29yh2oz9pBQF0EBoAHwJCxMAxgNQfpjuUQE2QZQ9HfQyP52YLSOH1LpA28hv/FTJBtswR04IUBR3TPAZY4acHFJT7wMZAxA8Lt5FdvQlTNum7gPbsizJ/xNIPDzxf/ojvhyyz+ADV9kCofCvuM8l6/vDm2Q85n74CwuZzRj4m/dndT12hP1aW//hWPGT84HWQ6NlclP9gHAgkWN4+wm3mqRZwDYjWN/VAJDzq7+tbCX2r0R+yfIVWnA5xb6T2qDXQp/y9ij0K3vnPXvkKRV1XtV8R5GPYawjyoXde4xL5h8L1x/r15ZFmXz7qDfIn+DdLfIX+uCX504BnVH6FsFf0FZ1fybHrz2H3/HyF+uKDLT794frps4dPfO8zYLaZBkHMzAHagmR/tBeq/8OpT8/PpJqNoH5+VJj3IaDMhI0fzoPfKk47F6o7qI0PbGD2b8WH459pAdQvwrk8tuUf0vVRaoEb37z0UQnAq5myAMkCvPCx3clmdVv/5WvRZ9nnlwIw0j/d5swcDwISmGzeEoHkAI1MF/uPu4+mZr7585bvkTYg373y65w9n6G5AQXk9t5Lfobeu/vH/qvowcbpl7mPnZcEQ8F/H2M/9pOO/wK2Z91YzeK+bYbm9unZ1v6jEHPSAIldf67b5UcWziv+Awi4CEO/+UeQ4+PCzp5U0HYPho+792B4J/nPEHAYCH6QK4ACezDhH5cB6zR+3YNy583q/rDfD7XKN11+f5ihe9tR/vbyTglPHzx7PDAc5N6Xdi54CAhmsCC4fwsj8O5/2P09ZwHqAo3IvH3FGM+nGNonwdUC9xzXpoIA9QgKIyhqQeK+5+O4Q2IOjWIuHng4S9gMRrIoQXr0wgZ4byH4fa7l8SwJ7pEUO2Nhge/SDsuiqIcyDoF6GO0uUAJ3bA93fPfH1BTk2FO9N3Vm2300orMZnlr+9uLQJBgpkK3IvX1WCGzYjMkkmuAsJtovXYES8cqsiirdJHaij5eEtofeKi5CS0Tp5pJuHTFtNWzQ5PsodUZ0F+BhzURKmx4Dz2SN45nxmSXXHEXL5UbzcmmwG0ouFvc60AR40fkIufXcIlu48Uo8OpiqKlqNt6rQHLebVUCfPVF3a9m/riq0abuhvk0dK7vDvoitSA+KapBki6bMfLlBdEBo/taXWXOJEbmYHan7Ra2cTN3oqBap9i7bHXexlKt0qVz4PiqJjb3dV4yKti5ubOrrKb9ma2LnL+G1fXGtUjhOW59coGcrla763jhGycKdHFpGETlZIVu92FxpB3biir7dduG2ajVcctbAT/6qO7QXFnaU4sLSuBY7WyNVbf4q1FxVWze3qnYBuRunu3rFu2mhEsphWN5LWlnjOmMNexO/cOZQ9OdxZClRpNJUqmBKJ4VrfGNVCc/xVDEMUaCLeFJsZtDleDtEOkdNPJE3eE+J1tWIa6pcJOWErTmn3CnVZtIYRcY9fNGPznl5LRAl39/MKuep1AQQ7qlks6Lu3G1SBWzFhUcynOSAIrb1vVZMK18TeTHCtrpB8Lso3W5L+F4ZKiuHJr/FV1nC7ihW3tRrR3WXUYF68Rq5K2Sy0qXLel210rBPtmvMDQZx2BJBekpXSHJYtXIwMqzIJSw8eO0dG7LR2sTCVkjvMLB7SYy2bVz2EWqI8ULf+I2n10AGc18tQMeH6R2iIKnCajR/XdTqihL4pSmGcr2GkaWwVhaXfI8n6CBMNIIUDewwt5um6LHhpcfbtuONfR/LyIKykbjQz0kYZ+pymUa35bTW8FwV9tTePYfcYequVzHt0yLMmmWCc1uxxqZbWNxzQoprNajhPqj1ux+jMqzblyN7lpnj1mjdDMvPWzwsuXu3D3sNO6niOKGNW+q+zm2siN9s9VpbUsKmBg5gkMnr2ZZgWBK5CWlHFBNCBhLCpeSm3iT0ykhX5+BIHlcrwiXbVelOqZQyJR/QibQipzOsSkwylAV7Y1lJkonktOHY+i4JSrsVBYGs+Ljl4J1q0rvFIh4mZW/xK3cxCD27vFGcdRK8tYmujmf7vlZWVVYfiexKOeEyWRTwxXJWjZ4KYoMJ2cZEnPtte89cLTG19NzwHnm/coo1XsLKONELNc13dxwrlLuksXdlpxbmMrvFk47zIzNd8AynWwdulviq0I6ep/JnWWncSg0JOr5szhrPbLXYY3SeH5BBFLm9s+yog8kfjP5qnjE0aI+15kgIUQjlYWsXh5GcWpVrTka1LsT7advR/mldaQKNFjaCuy69TpNupVKE7tGEVa7Wt91FXzG+zw9OeFfDBg92grgdJsvcWBfJI6/JatpiFqua4sh0Xb+kIv4ghpqz2V7gdnvNZQMG8bzO5Fsu3zf+wROOjk0L5+EehIinEKdwmy7q0ihUdG0OzX6aanvaVjRWbdtk2l8Itlkkxl5HspXjdx7MrHZj0q5ZueiFg0fwpbSX3Qkbz5LrbOgh6XnZhVNasTZkJdXtboqjlaSKh7YoEr8yG5Ze3z0QKopVGNzYe4PaXOT1mafwXq1P5KGj9N2ZQzznql3WWMZ09hAwuGDSZzdiSqytNIuMMeCys3hOjFy4x+Fyp0phDZ8sX0STKWvbmr96MmvIru+oSQEvyx2dW3vnEHqmdU8mGGOwfbhZ0Mcii3w1p+120g/IssaRpqKF9pxzJNdJzGZ92raK4V17vR1vvFA2iUmQqSN3nDT522KXsEeKHkTL0V2zjAVfWh6WxX2PB4YRnxJ8nQnOdatT7QG9LPADou9UTy1JU18fzTph78dOsAvn1N82xvEGXzblKsfPqrSQD9G01ZB+8im4KfbhNTHtBs1uqoMpliCT9UlIl6PfU8hp2Iwcm+9PQ4/fohsdOXF518tTQOzEWznEKj8NO/JUn5JAYatYvJ58w7msEPKwFMR1Fx3ZeJXrvbHDkXE19i53Ms4+p6j7lG6n5Xm7RrfXaHfa3hllOV3SJWXid3MMjN4KCgHZafq1I7zbfQT72iRoV0oCLHz2BuFG8pF44FC2OtybEc/brtB2R5PfcXhM+qv9hBX0yQ29i2QarDX2zHmzu9tDdJ7M8JgsQ9Mh1qPsjnuTCDzpKKn7DDFubF3ScEyxMKAyL4ioCwePZVmb1srhmnNDodcyVMo4sSRydfOHplgeokPlKALTGzoVmmWyOC8MU2KkYlOCGoqNmLU6ueQ69lDkzK2i6LI63jltWPY50Ud7+FYHGSkPu2vVC+boKzhNXY5WrJH9qpGkwzWOwmDPm04sdWq5r+3jtE7G67XLHJFn8IW6q7u+jMqxy1ZjiWPM7iIXR7ynr3FSUAQ1GBUoiqR3zXQeval13XvlCV9QTHFyR1fFOqs7me3y1MZEbtrs7u67RkXS+bFsU5m9RAobFtoCM8/2zc2mLd+b1w0R6LvkEpTI2Ywn1QVxaebHJE0MN6xHB4vVCi3HTBhKDeXi81GpJkSW7JjbALISWX6kt1l5lfy9olYxvooyGU58HHZAE8YEqxpR9eLeGsNSELguClN0Wy/EVl0spL0aK6mB73fHRE5Xoy2LJGbsDqa/4kU+pbzLNseCyy0iehljuOZ6ia9TtS18uEdtP0saNlrtcvNUc0lV8uS5LTX9ZsuxcBKxa6hYaLMtk0LkSBgTD+Q9TYpTN0Wpnao7mo+75sxyV/0Yj0K+vqg4GcCmf9yK4srreVHG7BTEWK7E40XqNzA/ROhIhrYJLxkznDb7yvHVTnfIUV1xwcZD1W6f9gR2ibpolMO9SmdHXFxSMDEmniZaNzpVYhFxrqQOFPWyK8ZtHC6XlisTUQ73c7G5rT23xjZSzANqiwbZ9Na7bWCfd6Uu5ieR4dZJ5Q3YiRpBPQn7ANnXZl0sQRO0wFXcpXZO26A9LcnmvuVPMraDeWk9JnlGXOlB9jBetS3VPgX27cA1JbJzslyP9XNVnCk7NLhGMG7XtZbukcLgT2cK4ZDygE+bUss92196WXbOpR1+boZLst9xqTExqZ1flvy29NFhsW0q7OgZJ1dseoNQ2yVsEW6x6QyP1UWjlK6xYphDJ7UraaOnomZ3xF6uhfxwt20npVPpBDppdLKim6Vby2HS+jza+iJsRr5mXjL4Mm4jjDaD41WTcOxySofaDhGxFFrUoE7xuOqM5eR6fGnt7ssNdVooarisSA33Xd0flHIdGqmebPgDg/ioym9sVlH2m2uJ0nJphdtWUoXzVa6P6cShVZmoYHNMRhpeVKJ3VWOzHySrqcdLMC5u3CbnfMq3PYMarXHbLTPrSvuiKMRUrHJ9YK2E0Mg0TpeL9VjGlqy7rX8cjryB1rfTFTihPmKjLdSs5uGMmRu7+6jkgTOGoBi1l4M2ESqmE9jGmM7oir/qOXouzoFqKRrjJDeVh53c24nczWq0c1rQGTUOaqHwXa9yJYXf3AI0hmF9wnnBso4XLtNEZYc1+v10AW4zw3y1cXZT4/GHpnPNOipGUG63NLfGJxKRw/kLyEVI7IhdGtI8dxUbObF2nCvvNLrI+uRsnKWlUi2NimuNjWsbdJQadtYZvarE677zBn/N67aBUeres5KLYdzU6nLqukxzudqKpgR1t8SWPG77znRN8kJ1PKfHys3YmTC90O91fOyoM840ROtdmxvY4dHwRVELL2qORKubPUKyUbraDusj6JkPsE6bGh8jh+amFcOohMZR3Vpq3/V3W+aNq6NRR4HXigg5J4pk1IUq8JVgkyc/LuvgaIWGmVPwpG6asWaqk7TvTvgItiCTeBADDW84BE00arDXoXXpl/jU4t0omovCvhdY0eWOf7hvr9YtIjeFusLZq3/AwqLIlZTpq6YeRHpCFsKxWN52jjwBQvEORIdqtG2g+5PqkMvGFhP+FvVy0JpENx70420VLsoSKS1WRFRKv1HGTjM5riLxjuXW62HgKDEIaCQ+hQHuJJrp2TfZmijU7Zd1bPpmE/gNLgiWbktRsSwv10C/HU23HLFqFy1ObN0il8X67uCTLt+FseyYFXDm6aKQDEEhhGMEuiltLt09YYXCDow2YnIU7DJO6KU3whJsEhemLMI1ibQb0O2xE0PVu0jGYAlPAyGrFYxk1HOAIQjOo5t9fZgqfdNy2DZdDxTMoAjdNUpi4lbMHCvacZeWoVyuRjVeOxv2siEQQH+XSJFL+gYFnH5NvWmBZ94i5q/sCtmZnhK4F7IJYr9HZddyvfaqlKsDvDOFsKgy9hRunPA4cPe96AA4f9mvlJw66vyZDSJxiVoTPUTMRlr6Gh7ql+mKJ0sc7N7XWCQVXbHfF9x+a8NYsJEP9zJj4PYy4YzU38J4dRfo8NjwYt5JS810zoQcIithWOb7Zrk9y5K+Uh3U2yboibxgzuidDY+g5b12uCGOcppqlTy2Gc7YeCC43bYXe0+wjuaY5SpSy6reljStKCJr69E9vsnl4r6jJJkk1lif2BTN3p3OSmXRZcguCTjBQSLCVotGJtcFSrV+pFyQ+pbTZaNsehsbqHLitKRY0PYhJ22y6NZ16rT1gb5WU0/TRn6y7Ao779XB8+7SIkjSExWdOfjqoTnqEycXP25O/Dlh+cC7jkd75PU48MQyGh26wReyKePO1idP0z3sdr1u4RNrbxuizAdfx9uASkiyYcrVhiHIdg8rFWJhCzjTMIzCcvvgWAk5lacrNmCsVtpt4bPX9HZX1IVzQ1Yw24QMzQpwxPCJdmFie3s5Zs4QqRuOouqSKmVD8PSjGhkDGakoczFTFS9hYSo7nrKFhatOjHM45BwP9gK2usivBaak0v2qbe1cSk/ouT5vLQYLXDtarcaCqo0FXuzLKhDGxX0ZWhrDSPqiRXeqUxa164bFFmGMsIoQLs9RQSnkUdwfLse0xc8wAvM3zzMx+nhXhQIw0hqwLRrsCsx0hES+BvVt6EJBJiRp1P3WTpFM8QaD0C41GhHk8nY8GRQsqac0OYjmQCwJ4nS5UxEjbKi2VlxTx42CXS5KU4ClQ4VLDSKBrTlpMz2JLtJiyMjj2ae7g71Z4CsN1F6b7XFEyFraGpm2ZNyrhfk3dn8xjvRJa7U7XAh7E0S2YPLe6Zi7WWrz27srsGW3y4tLJAyUsFwMPEpvLwG1sMO69U5WZw5jeqPxnocv8NECm1w4NK9TOU0HTtcwxXQFxEi3ApLUgXImW7jTxvK23BNRNm53i2MuR6eqRFknNy8mcRL5bkeohXo9i+3iaDma0NZsl8F3w09dZHGR7zC5OKt6EqCwY/ievEOHPHJMcbEVstOGsvjFMs9Kw89Sa3G7wRgy7L2uEy+TH8OLkNKa1O1WbuA4MZwpKaguaTeuPZRUmMTFE5Y4kIxEKtvDzRiUsT3IbMfvfGuXEIMX64RPb8pOK3ghMqpVZLf6RaS82kXoIvBsvJYl8X5fSEbf+4k8GLYZLVpY05C1vhbYUDuSJ56v9tQSwy5jdkicOPZTsKff++FuCQo6G8XLUV4DrysnOSBHubqiaCDduev6VLi8bDFC18tZaC6dJNkwDnN1V35RHajMnoKuPHC3skK7DWzVoLatyYOxXFzJq4dhHCtfkP6WIze96rv2Qpcw2cCrUjJAi7Uzx7M3gS1+7ROsAfrQJbHbDLfjckcId8mSmx1JULdsQafYcjKihRPreYBk+wOhsGWaVE0xyvsewzOiZZlwMpcIak+uwsQ46HbFvcSekIkTsJJWjpqM5wvWRfV1sKA7huj3Nz8E1f5QyCGx9ffCMGgHdxfImBFrHEcXLtx47Qa/b1TlYBzOu3WpeKivyHllwwcvGqzRvd7354S6nJx+022M7c12L6DXSAGrekvW9MjUABFsKdemFTFqCtYaC+B2Cu1ixdAQOpny14q8SRy1Oy6KeO0jG1+qMuXkJNtwkOtdfXU4E2UO29JdTIZSMzCyLqZRWuJk3CmgGd3c8Fxz5So42sG0QG/C6Rq4ab1bRdsbo1F9soFB0Ze1PAaMyHHc3/728vllPpV5nq38659JzF97/z/79v3ti/L3k9THqQroXL8+1vr638jx988vjRsDKd4OE9qsD59fwv/Xo4Qvf3kQN88Z335kMJ/tDt37EVNnh/OP697sMJ+LxLk/n2O/fH4/zph/6AMWmH8hAB7+OFh/HATNRy4z9tvZ2Szm8wwPSEe8oq/Ey+//B8DWxB6MKAAA -->
