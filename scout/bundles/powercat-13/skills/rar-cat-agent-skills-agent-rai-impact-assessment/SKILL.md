---
name: "rar-cat-agent-skills-agent-rai-impact-assessment"
description: "Draft a Responsible AI impact assessment for an AI agent, covering affected people, action authority, harm scenarios, controls, and residual risk."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_rai_impact_assessment", "rar_sha256": "91cdef0024a5140154f669ed477d2d354102a7ea1ffa624aee7bd4fcf2323387", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Arindam Choudhury", "tags": ["responsible_ai", "agents", "architecture", "risk_assessment", "governance"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/agent_rai_impact_assessment`. The original RAPP
agent is preserved byte-for-byte in `agent_rai_impact_assessment_agent.py` and in the RCI capsule.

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
