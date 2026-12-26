---
name: "rar-cat-agent-skills-exam-prep-learning-plan-builder"
description: "Build a personalized study plan app for an exam or certification: overview timeline, day-by-day schedule with a calendar picker, domain breakdown, one-click .ics download, and a notes tab to track confidence over time."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/exam_prep_learning_plan_builder", "rar_sha256": "f8eb6a903f23e4573ab5540262b731e4355c05df45980fc01dee4f5b3196a9d5", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "4.0.4", "author": "Michael Heath", "tags": ["planning", "productivity", "learning"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/exam_prep_learning_plan_builder`. The original RAPP
agent is preserved byte-for-byte in `exam_prep_learning_plan_builder_agent.py` and in the RCI capsule.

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

Exam Prep Learning Plan Builder — Build a personalized study plan app for an exam or certification: overview timeline, day-by-day schedule with a calendar picker, domain breakdown, one-click .ics download, and a notes tab to track confidence over time.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/exam-prep-learning-plan-builder/
  Upstream author: Michael Heath
  Upstream version: 2.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "constraints": {
      "description": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
      "type": "string"
    },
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
      "description": "What is being designed.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `exam_prep_learning_plan_builder_agent.py` and embedded as the fenced Python below (sha256 f8eb6a903f23e457…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `exam_prep_learning_plan_builder_agent.py` first:

```bash
python3 exam_prep_learning_plan_builder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 exam_prep_learning_plan_builder_agent.py   # or on stdin
python3 exam_prep_learning_plan_builder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/exam_prep_learning_plan_builder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/exam_prep_learning_plan_builder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/exam_prep_learning_plan_builder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Exam Prep Learning Plan Builder — Build a personalized study plan app for an exam or certification: overview timeline, day-by-day schedule with a calendar picker, domain breakdown, one-click .ics download, and a notes tab to track confidence over time.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/exam-prep-learning-plan-builder/
  Upstream author: Michael Heath
  Upstream version: 2.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/exam_prep_learning_plan_builder',
    "version": '4.0.4',
    "display_name": 'Exam Prep Learning Plan Builder',
    "description": 'Build a personalized study plan app for an exam or certification: overview timeline, day-by-day schedule with a calendar picker, domain breakdown, one-click .ics download, and a notes tab to track confidence over time.',
    "author": 'Michael Heath',
    "tags": ['planning', 'productivity', 'learning'],
    "category": 'general',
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
        "upstream_slug": 'exam-prep-learning-plan-builder',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/exam-prep-learning-plan-builder/',
        "upstream_version": '2.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '95d74accd9a2e34a',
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.75, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:planning', 'word:plan'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class ExamPrepLearningPlanBuilder(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ExamPrepLearningPlanBuilder'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'constraints': {'description': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being designed.', 'type': 'string'}},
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
    print(ExamPrepLearningPlanBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
