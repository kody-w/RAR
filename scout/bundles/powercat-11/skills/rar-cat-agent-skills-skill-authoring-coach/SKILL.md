---
name: "rar-cat-agent-skills-skill-authoring-coach"
description: "Help makers design concise, reusable Agent Skills with clear triggers, instructions, resources, and packaging."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/skill_authoring_coach", "rar_sha256": "a60a4d9f25c687360546b3838533429beb065784872cb5cc19ca4b2c5e12194e", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Simon Owen", "tags": ["skills", "authoring", "documentation", "productivity", "agent"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/skill_authoring_coach`. The original RAPP
agent is preserved byte-for-byte in `skill_authoring_coach_agent.py` and in the RCI capsule.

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
