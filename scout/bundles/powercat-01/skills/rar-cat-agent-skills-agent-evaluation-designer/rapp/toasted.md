---
name: "rar-cat-agent-skills-agent-evaluation-designer"
description: "Points to \"Agent Evaluation Designer\" in \"CAT Agent Skills\" and doesn't do it itself: Design a rigorous, platform-aware evaluation for an AI agent - define what good looks like, pick the right grading method, build a test set, and turn results into a defensible go/no-go decision."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_evaluation_designer", "rar_sha256": "e9a662cedc9849d80bafe605bc21962551c7eb80e34b1a5d6b1a8562e3a0f601", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "James Papadimitriou", "tags": ["evaluation", "testing", "quality_assurance", "go_live", "decision_making"]}
---

Agent Evaluation Designer — Points to "Agent Evaluation Designer" in "CAT Agent Skills" and doesn't do it itself: Design a rigorous, platform-aware evaluation for an AI agent - define what good looks like, pick the right grading method, build a test set, and turn results into a defensible go/no-go decision.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_evaluation_designer_agent.py` and embedded as the fenced Python below (sha256 e9a662cedc9849d8…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_evaluation_designer_agent.py` first:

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
Agent Evaluation Designer — Points to "Agent Evaluation Designer" in "CAT Agent Skills" and doesn't do it itself: Design a rigorous, platform-aware evaluation for an AI agent - define what good looks like, pick the right grading method, build a test set, and turn results into a defensible go/no-go decision.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Agent Evaluation Designer',
    "description": 'Points to "Agent Evaluation Designer" in "CAT Agent Skills" and doesn\'t do it itself: Design a rigorous, platform-aware evaluation for an AI agent - define what good looks like, pick the right grading method, build a test set, and turn results into a defensible go/no-go decision.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(AgentEvaluationDesigner().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
