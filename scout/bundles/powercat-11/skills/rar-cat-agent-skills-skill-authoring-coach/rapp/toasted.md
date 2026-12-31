---
name: "rar-cat-agent-skills-skill-authoring-coach"
description: "Points to \"Skill Authoring Coach\" in \"CAT Agent Skills\" and doesn't do it itself: Help makers design concise, reusable Agent Skills with clear triggers, instructions, resources, and packaging."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/skill_authoring_coach", "rar_sha256": "ce0ef31efb8e5d0c120355af5a1f0affb39222bae21b736a8ed5cab692bb4319", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.4", "author": "Simon Owen", "tags": ["skills", "authoring", "documentation", "productivity", "agent"]}
---

Skill Authoring Coach — Points to "Skill Authoring Coach" in "CAT Agent Skills" and doesn't do it itself: Help makers design concise, reusable Agent Skills with clear triggers, instructions, resources, and packaging.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/skill-authoring-coach/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `skill_authoring_coach_agent.py` and embedded as the fenced Python below (sha256 ce0ef31efb8e5d0c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `skill_authoring_coach_agent.py` first:

```bash
python3 skill_authoring_coach_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 skill_authoring_coach_agent.py   # or on stdin
python3 skill_authoring_coach_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/skill_authoring_coach_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/skill_authoring_coach_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/skill_authoring_coach/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Skill Authoring Coach — Points to "Skill Authoring Coach" in "CAT Agent Skills" and doesn't do it itself: Help makers design concise, reusable Agent Skills with clear triggers, instructions, resources, and packaging.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/skill-authoring-coach/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/skill_authoring_coach',
    "version": '2.1.4',
    "display_name": 'Skill Authoring Coach',
    "description": 'Points to "Skill Authoring Coach" in "CAT Agent Skills" and doesn\'t do it itself: Help makers design concise, reusable Agent Skills with clear triggers, instructions, resources, and packaging.',
    "author": 'Simon Owen',
    "tags": ['skills', 'authoring', 'documentation', 'productivity', 'agent'],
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
        "upstream_slug": 'skill-authoring-coach',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/skill-authoring-coach/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '7e613fc0beb43d96',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 1.0, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['word:design'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class SkillAuthoringCoach(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SkillAuthoringCoach'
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
    print(SkillAuthoringCoach().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
