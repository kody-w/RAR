---
name: "rar-cat-agent-skills-agentic-transformation-advisor"
description: "Build a leader-ready agent adoption pack from Microsoft Learn's transformation patterns, maturity model and agentic Center of Excellence guidance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agentic_transformation_advisor", "rar_sha256": "c5afccc7f2e97a24113cba5db54d9bf7648de040909d6cd1ea4d59d6ac8cacba", "source_kind": "rar-agent", "source_commit": "060b4f6fb65a5f7efa0ea8ab78b05bb9c6f6cabf", "version": "3.0.0", "author": "Manuela Pichler", "tags": ["agents", "adoption", "maturity_model", "center_of_excellence", "transformation", "strategy", "microsoft_learn"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#agentic-transformation-advisor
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agentic_transformation_advisor_agent.py` and embedded as the fenced Python below (sha256 c5afccc7f2e97a24…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agentic_transformation_advisor_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#agentic-transformation-advisor
  Upstream author: Manuela Pichler
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/agentic_transformation_advisor',
    "version": '3.0.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#agentic-transformation-advisor',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '674e918c25d8214c',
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
