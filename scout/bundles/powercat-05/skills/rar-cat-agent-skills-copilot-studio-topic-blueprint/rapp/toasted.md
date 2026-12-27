---
name: "rar-cat-agent-skills-copilot-studio-topic-blueprint"
description: "Turn a one-line use case into a build-ready Microsoft Copilot Studio agent blueprint: recommended agent type and orchestration, topics, tools, knowledge, variables, a welcome Adaptive Card, security and Copilot Credits notes, and a first test plan."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_topic_blueprint", "rar_sha256": "06ac8f30679ccaba8144aa10c8f7e1b3e7e99e076c0c208dd59fc4077f29ed51", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Elliot Margot", "tags": ["agent", "blueprint", "topics", "design", "power_platform", "orchestration", "adaptive_card"]}
---

Copilot Studio Topic Blueprint — Turn a one-line use case into a build-ready Microsoft Copilot Studio agent blueprint: recommended agent type and orchestration, topics, tools, knowledge, variables, a welcome Adaptive Card, security and Copilot Credits notes, and a first test plan.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_topic_blueprint_agent.py` and embedded as the fenced Python below (sha256 06ac8f30679ccaba…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_topic_blueprint_agent.py` first:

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
Copilot Studio Topic Blueprint — Turn a one-line use case into a build-ready Microsoft Copilot Studio agent blueprint: recommended agent type and orchestration, topics, tools, knowledge, variables, a welcome Adaptive Card, security and Copilot Credits notes, and a first test plan.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'Copilot Studio Topic Blueprint',
    "description": 'Turn a one-line use case into a build-ready Microsoft Copilot Studio agent blueprint: recommended agent type and orchestration, topics, tools, knowledge, variables, a welcome Adaptive Card, security and Copilot Credits notes, and a first test plan.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(CopilotStudioTopicBlueprint().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
