---
name: "rar-cat-agent-skills-copilot-studio-topic-blueprint"
description: "Turn a one-line use case into a build-ready Microsoft Copilot Studio agent blueprint: recommended agent type and orchestration, topics, tools, knowledge, variables, a welcome Adaptive Card, security and Copilot Credits notes, and a first test plan."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_topic_blueprint", "rar_sha256": "06ac8f30679ccaba8144aa10c8f7e1b3e7e99e076c0c208dd59fc4077f29ed51", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Elliot Margot", "tags": ["agent", "blueprint", "topics", "design", "power_platform", "orchestration", "adaptive_card"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/copilot_studio_topic_blueprint`. The original RAPP
agent is preserved byte-for-byte in `copilot_studio_topic_blueprint_agent.py` and in the RCI capsule.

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
