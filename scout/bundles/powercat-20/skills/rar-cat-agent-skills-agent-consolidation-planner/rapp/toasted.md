---
name: "rar-cat-agent-skills-agent-consolidation-planner"
description: "Explore your agent inventory, review governance gaps, assess functional overlap, and discover line-of-business opportunities from supplied CSV exports."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_consolidation_planner", "rar_sha256": "cf563f9850727a8fd5a3b8504b224b3cfd15ef83dafe730c79a6ca6b22eedcef", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.5.6", "author": "Alex Clark", "tags": ["agent_inventory", "governance", "consolidation", "agent_discovery", "csv"]}
---

Agent Consolidation Planner — Explore your agent inventory, review governance gaps, assess functional overlap, and discover line-of-business opportunities from supplied CSV exports.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_consolidation_planner_agent.py` and embedded as the fenced Python below (sha256 cf563f9850727a8f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_consolidation_planner_agent.py` first:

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
Agent Consolidation Planner — Explore your agent inventory, review governance gaps, assess functional overlap, and discover line-of-business opportunities from supplied CSV exports.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.5.6',
    "display_name": 'Agent Consolidation Planner',
    "description": 'Explore your agent inventory, review governance gaps, assess functional overlap, and discover line-of-business opportunities from supplied CSV exports.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(AgentConsolidationPlanner().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
