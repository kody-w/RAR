---
name: "rar-cat-agent-skills-idea-refiner"
description: "Points to \"Idea Refiner\" in \"CAT Agent Skills\" and doesn't do it itself: Refines an existing plan, decision, or draft through relentless, branch-by-branch questioning. Grouped in batches of 2-5 with recommended answers, pulling facts from Work IQ where possible, until every part has been fully thought through."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/idea_refiner", "rar_sha256": "41919b74f37a0bd0841bba6bb693bb33795beb2b418be1bf8cbd21d67c052b28", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Mathias Salomonsen", "tags": ["productivity", "planning", "decision_making", "refinement", "brainstorming"]}
---

Idea Refiner — Points to "Idea Refiner" in "CAT Agent Skills" and doesn't do it itself: Refines an existing plan, decision, or draft through relentless, branch-by-branch questioning. Grouped in batches of 2-5 with recommended answers, pulling facts from Work IQ where possible, until every part has been fully thought through.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/idea-refiner/
  Upstream author: Mathias Salomonsen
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `idea_refiner_agent.py` and embedded as the fenced Python below (sha256 41919b74f37a0bd0…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `idea_refiner_agent.py` first:

```bash
python3 idea_refiner_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 idea_refiner_agent.py   # or on stdin
python3 idea_refiner_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/idea_refiner_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/idea_refiner_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/idea_refiner/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Idea Refiner — Points to "Idea Refiner" in "CAT Agent Skills" and doesn't do it itself: Refines an existing plan, decision, or draft through relentless, branch-by-branch questioning. Grouped in batches of 2-5 with recommended answers, pulling facts from Work IQ where possible, until every part has been fully thought through.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/idea-refiner/
  Upstream author: Mathias Salomonsen
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/idea_refiner',
    "version": '3.0.4',
    "display_name": 'Idea Refiner',
    "description": 'Points to "Idea Refiner" in "CAT Agent Skills" and doesn\'t do it itself: Refines an existing plan, decision, or draft through relentless, branch-by-branch questioning. Grouped in batches of 2-5 with recommended answers, pulling facts from Work IQ where possible, until every part has been fully thought through.',
    "author": 'Mathias Salomonsen',
    "tags": ['productivity', 'planning', 'decision_making', 'refinement', 'brainstorming'],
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
        "upstream_slug": 'idea-refiner',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/idea-refiner/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'c2953430c0264e89',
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.5, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:planning', 'word:plan'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class IdeaRefiner(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'IdeaRefiner'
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
    print(IdeaRefiner().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
