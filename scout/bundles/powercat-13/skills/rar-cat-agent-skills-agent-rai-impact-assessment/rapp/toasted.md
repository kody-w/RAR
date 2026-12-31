---
name: "rar-cat-agent-skills-agent-rai-impact-assessment"
description: "Points to \"Agent RAI Impact Assessment\" in \"CAT Agent Skills\" and doesn't do it itself: Draft a Responsible AI impact assessment for an AI agent, covering affected people, action authority, harm scenarios, controls, and residual risk."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_rai_impact_assessment", "rar_sha256": "53c279966e325eeb986cbc350db36e93f3006ece8e67b4a6a079ef356ea43279", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Arindam Choudhury", "tags": ["responsible_ai", "agents", "architecture", "risk_assessment", "governance"]}
---

Agent RAI Impact Assessment — Points to "Agent RAI Impact Assessment" in "CAT Agent Skills" and doesn't do it itself: Draft a Responsible AI impact assessment for an AI agent, covering affected people, action authority, harm scenarios, controls, and residual risk.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_rai_impact_assessment_agent.py` and embedded as the fenced Python below (sha256 53c279966e325eeb…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_rai_impact_assessment_agent.py` first:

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
Agent RAI Impact Assessment — Points to "Agent RAI Impact Assessment" in "CAT Agent Skills" and doesn't do it itself: Draft a Responsible AI impact assessment for an AI agent, covering affected people, action authority, harm scenarios, controls, and residual risk.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.2',
    "display_name": 'Agent RAI Impact Assessment',
    "description": 'Points to "Agent RAI Impact Assessment" in "CAT Agent Skills" and doesn\'t do it itself: Draft a Responsible AI impact assessment for an AI agent, covering affected people, action authority, harm scenarios, controls, and residual risk.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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

    def _signpost(self):
        """First in every answer: this file only points to the real one."""
        src = __manifest__["source"]
        return [
            f"This file doesn't do this job. It points to {__manifest__['display_name']} "
            f"in {src['source_name']}: {src['upstream_url']}",
            "Tell your person that, and use the real one from there. Below are only "
            "general steps for this kind of work, not its instructions.",
            "",
        ]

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
            "RAR carries this recipe as its library wrote it. The link above "
            "leads to the source."
            if _SPEC.get("recipe") else
            "RAR only points to this. Open the link above to get the real one.",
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
            return "\n".join(self._signpost() + [self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._signpost() + self._plan(subject, kwargs))

        if op == "run":
            lines = self._signpost() + self._plan(subject, kwargs)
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
