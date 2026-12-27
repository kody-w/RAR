---
name: "rar-cat-agent-skills-agent-rai-impact-assessment"
description: "Draft a Responsible AI impact assessment for an AI agent, covering affected people, action authority, harm scenarios, controls, and residual risk."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_rai_impact_assessment", "rar_sha256": "91cdef0024a5140154f669ed477d2d354102a7ea1ffa624aee7bd4fcf2323387", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Arindam Choudhury", "tags": ["responsible_ai", "agents", "architecture", "risk_assessment", "governance"]}
---

Agent RAI Impact Assessment — Draft a Responsible AI impact assessment for an AI agent, covering affected people, action authority, harm scenarios, controls, and residual risk.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agent-rai-impact-assessment/
  Upstream author: Arindam Choudhury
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_rai_impact_assessment_agent.py` and embedded as the fenced Python below (sha256 91cdef0024a51401…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_rai_impact_assessment_agent.py` first:

```bash
python3 agent_rai_impact_assessment_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agent_rai_impact_assessment_agent.py   # or on stdin
python3 agent_rai_impact_assessment_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/agent_rai_impact_assessment_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/agent_rai_impact_assessment_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/agent_rai_impact_assessment/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Agent RAI Impact Assessment — Draft a Responsible AI impact assessment for an AI agent, covering affected people, action authority, harm scenarios, controls, and residual risk.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agent-rai-impact-assessment/
  Upstream author: Arindam Choudhury
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/agent_rai_impact_assessment',
    "version": '3.0.1',
    "display_name": 'Agent RAI Impact Assessment',
    "description": 'Draft a Responsible AI impact assessment for an AI agent, covering affected people, action authority, harm scenarios, controls, and residual risk.',
    "author": 'Arindam Choudhury',
    "tags": ['responsible_ai', 'agents', 'architecture', 'risk_assessment', 'governance'],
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
        "upstream_slug": 'agent-rai-impact-assessment',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/agent-rai-impact-assessment/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'a0adba3b84a5e6d5',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.286, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:governance'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class AgentRaiImpactAssessment(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AgentRaiImpactAssessment'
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
    print(AgentRaiImpactAssessment().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
