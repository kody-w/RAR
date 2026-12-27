---
name: "rar-cat-agent-skills-agent-evaluation-designer"
description: "Design a rigorous, platform-aware evaluation for an AI agent - define what good looks like, pick the right grading method, build a test set, and turn results into a defensible go/no-go decision."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_evaluation_designer", "rar_sha256": "764a5bcaec3ad6ea85183b446b5d86163504a790b97a08be294e7088979eb32e", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "James Papadimitriou", "tags": ["evaluation", "testing", "quality_assurance", "go_live", "decision_making"]}
---

Agent Evaluation Designer — Design a rigorous, platform-aware evaluation for an AI agent - define what good looks like, pick the right grading method, build a test set, and turn results into a defensible go/no-go decision.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agent-evaluation-designer/
  Upstream author: James Papadimitriou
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
    "criteria": {
      "description": "Optional. The standard to review against, if narrower than the default.",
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
      "description": "What is being reviewed \u2014 a file path, URL, document or system.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_evaluation_designer_agent.py` and embedded as the fenced Python below (sha256 764a5bcaec3ad6ea…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_evaluation_designer_agent.py` first:

```bash
python3 agent_evaluation_designer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agent_evaluation_designer_agent.py   # or on stdin
python3 agent_evaluation_designer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/agent_evaluation_designer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/agent_evaluation_designer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/agent_evaluation_designer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Agent Evaluation Designer — Design a rigorous, platform-aware evaluation for an AI agent - define what good looks like, pick the right grading method, build a test set, and turn results into a defensible go/no-go decision.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agent-evaluation-designer/
  Upstream author: James Papadimitriou
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/agent_evaluation_designer',
    "version": '3.0.3',
    "display_name": 'Agent Evaluation Designer',
    "description": 'Design a rigorous, platform-aware evaluation for an AI agent - define what good looks like, pick the right grading method, build a test set, and turn results into a defensible go/no-go decision.',
    "author": 'James Papadimitriou',
    "tags": ['evaluation', 'testing', 'quality_assurance', 'go_live', 'decision_making'],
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
        "upstream_slug": 'agent-evaluation-designer',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/agent-evaluation-designer/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '3720321381209d5d',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.308, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:quality_assurance', 'tag:testing'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class AgentEvaluationDesigner(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AgentEvaluationDesigner'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'criteria': {'description': 'Optional. The standard to review against, if narrower than the default.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being reviewed — a file path, URL, document or system.', 'type': 'string'}},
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
    print(AgentEvaluationDesigner().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
