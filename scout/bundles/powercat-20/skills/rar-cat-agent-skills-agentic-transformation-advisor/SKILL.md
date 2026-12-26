---
name: "rar-cat-agent-skills-agentic-transformation-advisor"
description: "Build a leader-ready agent adoption pack from Microsoft Learn's transformation patterns, maturity model and agentic Center of Excellence guidance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agentic_transformation_advisor", "rar_sha256": "09ebe5ba2a3f51f2bb247232c08822f32de450ab72f94f59877eb9d849f9bb7f", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Manuela Pichler", "tags": ["agents", "adoption", "maturity_model", "center_of_excellence", "transformation", "strategy", "microsoft_learn"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/agentic_transformation_advisor`. The original RAPP
agent is preserved byte-for-byte in `agentic_transformation_advisor_agent.py` and in the RCI capsule.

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

Agentic Transformation Advisor — Build a leader-ready agent adoption pack from Microsoft Learn's transformation patterns, maturity model and agentic Center of Excellence guidance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agentic-transformation-advisor/
  Upstream author: Manuela Pichler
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agentic_transformation_advisor_agent.py` and embedded as the fenced Python below (sha256 09ebe5ba2a3f51f2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agentic_transformation_advisor_agent.py` first:

```bash
python3 agentic_transformation_advisor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agentic_transformation_advisor_agent.py   # or on stdin
python3 agentic_transformation_advisor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/agentic_transformation_advisor_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/agentic_transformation_advisor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/agentic_transformation_advisor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Agentic Transformation Advisor — Build a leader-ready agent adoption pack from Microsoft Learn's transformation patterns, maturity model and agentic Center of Excellence guidance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agentic-transformation-advisor/
  Upstream author: Manuela Pichler
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/agentic_transformation_advisor',
    "version": '3.0.1',
    "display_name": 'Agentic Transformation Advisor',
    "description": "Build a leader-ready agent adoption pack from Microsoft Learn's transformation patterns, maturity model and agentic Center of Excellence guidance.",
    "author": 'Manuela Pichler',
    "tags": ['agents', 'adoption', 'maturity_model', 'center_of_excellence', 'transformation', 'strategy', 'microsoft_learn'],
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
        "upstream_slug": 'agentic-transformation-advisor',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/agentic-transformation-advisor/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'fda5805e752ba5a8',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.5, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:strategy'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class AgenticTransformationAdvisor(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AgenticTransformationAdvisor'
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
    print(AgenticTransformationAdvisor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
