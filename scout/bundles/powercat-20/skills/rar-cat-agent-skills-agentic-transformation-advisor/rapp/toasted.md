---
name: "rar-cat-agent-skills-agentic-transformation-advisor"
description: "Build a leader-ready agent adoption pack from Microsoft Learn's transformation patterns, maturity model and agentic Center of Excellence guidance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agentic_transformation_advisor", "rar_sha256": "09ebe5ba2a3f51f2bb247232c08822f32de450ab72f94f59877eb9d849f9bb7f", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Manuela Pichler", "tags": ["agents", "adoption", "maturity_model", "center_of_excellence", "transformation", "strategy", "microsoft_learn"]}
---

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
