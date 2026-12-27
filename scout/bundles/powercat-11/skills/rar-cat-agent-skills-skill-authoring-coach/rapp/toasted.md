---
name: "rar-cat-agent-skills-skill-authoring-coach"
description: "Help makers design concise, reusable Agent Skills with clear triggers, instructions, resources, and packaging."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/skill_authoring_coach", "rar_sha256": "a60a4d9f25c687360546b3838533429beb065784872cb5cc19ca4b2c5e12194e", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Simon Owen", "tags": ["skills", "authoring", "documentation", "productivity", "agent"]}
---

Skill Authoring Coach — Help makers design concise, reusable Agent Skills with clear triggers, instructions, resources, and packaging.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `skill_authoring_coach_agent.py` and embedded as the fenced Python below (sha256 a60a4d9f25c68736…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `skill_authoring_coach_agent.py` first:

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
Skill Authoring Coach — Help makers design concise, reusable Agent Skills with clear triggers, instructions, resources, and packaging.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '2.1.3',
    "display_name": 'Skill Authoring Coach',
    "description": 'Help makers design concise, reusable Agent Skills with clear triggers, instructions, resources, and packaging.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(SkillAuthoringCoach().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
