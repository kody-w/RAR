---
name: "rar-cat-agent-skills-copilot-studio-topic-blueprint"
description: "Points to \"Copilot Studio Topic Blueprint\" in \"CAT Agent Skills\" and doesn't do it itself: Turn a one-line use case into a build-ready Microsoft Copilot Studio agent blueprint: recommended agent type and orchestration, topics, tools, knowledge, variables, a welcome Adaptive Card, security and Copilot Credits notes, and a first test plan."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_topic_blueprint", "rar_sha256": "5c94b9bac9ee42d15d43388161675123983c179bb133f69ccea5961c0d1f78bc", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Elliot Margot", "tags": ["agent", "blueprint", "topics", "design", "power_platform", "orchestration", "adaptive_card"]}
---

Copilot Studio Topic Blueprint — Points to "Copilot Studio Topic Blueprint" in "CAT Agent Skills" and doesn't do it itself: Turn a one-line use case into a build-ready Microsoft Copilot Studio agent blueprint: recommended agent type and orchestration, topics, tools, knowledge, variables, a welcome Adaptive Card, security and Copilot Credits notes, and a first test plan.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-topic-blueprint/
  Upstream author: Elliot Margot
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_topic_blueprint_agent.py` and embedded as the fenced Python below (sha256 5c94b9bac9ee42d1…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_topic_blueprint_agent.py` first:

```bash
python3 copilot_studio_topic_blueprint_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_studio_topic_blueprint_agent.py   # or on stdin
python3 copilot_studio_topic_blueprint_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/copilot_studio_topic_blueprint_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_studio_topic_blueprint_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/copilot_studio_topic_blueprint/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot Studio Topic Blueprint — Points to "Copilot Studio Topic Blueprint" in "CAT Agent Skills" and doesn't do it itself: Turn a one-line use case into a build-ready Microsoft Copilot Studio agent blueprint: recommended agent type and orchestration, topics, tools, knowledge, variables, a welcome Adaptive Card, security and Copilot Credits notes, and a first test plan.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-topic-blueprint/
  Upstream author: Elliot Margot
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_studio_topic_blueprint',
    "version": '3.0.4',
    "display_name": 'Copilot Studio Topic Blueprint',
    "description": 'Points to "Copilot Studio Topic Blueprint" in "CAT Agent Skills" and doesn\'t do it itself: Turn a one-line use case into a build-ready Microsoft Copilot Studio agent blueprint: recommended agent type and orchestration, topics, tools, knowledge, variables, a welcome Adaptive Card, security and Copilot Credits notes, and a first test plan.',
    "author": 'Elliot Margot',
    "tags": ['agent', 'blueprint', 'topics', 'design', 'power_platform', 'orchestration', 'adaptive_card'],
    "category": 'creative',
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
        "upstream_slug": 'copilot-studio-topic-blueprint',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-topic-blueprint/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '723332b6541aa653',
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.667, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:blueprint', 'tag:design', 'word:blueprint', 'word:plan'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class CopilotStudioTopicBlueprint(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CopilotStudioTopicBlueprint'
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
    print(CopilotStudioTopicBlueprint().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
