---
name: "rar-cat-agent-skills-exam-prep-learning-plan-builder"
description: "Points to \"Exam Prep Learning Plan Builder\" in \"CAT Agent Skills\" and doesn't do it itself: Build a personalized study plan app for an exam or certification: overview timeline, day-by-day schedule with a calendar picker, domain breakdown, one-click .ics download, and a notes tab to track confidence over time."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/exam_prep_learning_plan_builder", "rar_sha256": "3b24cf53678e3dcafd3ca16f3731f6355889bfc9d108446c76bc331397e74995", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "4.0.5", "author": "Michael Heath", "tags": ["planning", "productivity", "learning"]}
---

Exam Prep Learning Plan Builder — Points to "Exam Prep Learning Plan Builder" in "CAT Agent Skills" and doesn't do it itself: Build a personalized study plan app for an exam or certification: overview timeline, day-by-day schedule with a calendar picker, domain breakdown, one-click .ics download, and a notes tab to track confidence over time.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `exam_prep_learning_plan_builder_agent.py` and embedded as the fenced Python below (sha256 3b24cf53678e3dca…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `exam_prep_learning_plan_builder_agent.py` first:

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
Exam Prep Learning Plan Builder — Points to "Exam Prep Learning Plan Builder" in "CAT Agent Skills" and doesn't do it itself: Build a personalized study plan app for an exam or certification: overview timeline, day-by-day schedule with a calendar picker, domain breakdown, one-click .ics download, and a notes tab to track confidence over time.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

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
    "version": '4.0.5',
    "display_name": 'Exam Prep Learning Plan Builder',
    "description": 'Points to "Exam Prep Learning Plan Builder" in "CAT Agent Skills" and doesn\'t do it itself: Build a personalized study plan app for an exam or certification: overview timeline, day-by-day schedule with a calendar picker, domain breakdown, one-click .ics download, and a notes tab to track confidence over time.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(ExamPrepLearningPlanBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
