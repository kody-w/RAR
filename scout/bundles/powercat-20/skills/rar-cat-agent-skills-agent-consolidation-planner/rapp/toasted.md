---
name: "rar-cat-agent-skills-agent-consolidation-planner"
description: "Points to \"Agent Consolidation Planner\" in \"CAT Agent Skills\" and doesn't do it itself: Explore your agent inventory, review governance gaps, assess functional overlap, and discover line-of-business opportunities from supplied CSV exports."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_consolidation_planner", "rar_sha256": "ec93b1fd86998be15673f3c8ac611d7b2b6130e8f6bcd6ef141925682444544e", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.5.7", "author": "Alex Clark", "tags": ["agent_inventory", "governance", "consolidation", "agent_discovery", "csv"]}
---

Agent Consolidation Planner — Points to "Agent Consolidation Planner" in "CAT Agent Skills" and doesn't do it itself: Explore your agent inventory, review governance gaps, assess functional overlap, and discover line-of-business opportunities from supplied CSV exports.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agent-consolidation-planner/
  Upstream author: Alex Clark
  Upstream version: 1.5.5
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_consolidation_planner_agent.py` and embedded as the fenced Python below (sha256 ec93b1fd86998be1…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_consolidation_planner_agent.py` first:

```bash
python3 agent_consolidation_planner_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agent_consolidation_planner_agent.py   # or on stdin
python3 agent_consolidation_planner_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/agent_consolidation_planner_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/agent_consolidation_planner_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/agent_consolidation_planner/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Agent Consolidation Planner — Points to "Agent Consolidation Planner" in "CAT Agent Skills" and doesn't do it itself: Explore your agent inventory, review governance gaps, assess functional overlap, and discover line-of-business opportunities from supplied CSV exports.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agent-consolidation-planner/
  Upstream author: Alex Clark
  Upstream version: 1.5.5
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/agent_consolidation_planner',
    "version": '3.5.7',
    "display_name": 'Agent Consolidation Planner',
    "description": 'Points to "Agent Consolidation Planner" in "CAT Agent Skills" and doesn\'t do it itself: Explore your agent inventory, review governance gaps, assess functional overlap, and discover line-of-business opportunities from supplied CSV exports.',
    "author": 'Alex Clark',
    "tags": ['agent_inventory', 'governance', 'consolidation', 'agent_discovery', 'csv'],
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
        "upstream_slug": 'agent-consolidation-planner',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/agent-consolidation-planner/',
        "upstream_version": '1.5.5',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8c715cb94be62b59',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.8, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:governance', 'word:assess', 'word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class AgentConsolidationPlanner(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AgentConsolidationPlanner'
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
    print(AgentConsolidationPlanner().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
