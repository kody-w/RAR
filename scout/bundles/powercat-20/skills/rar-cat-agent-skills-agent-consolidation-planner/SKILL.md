---
name: "rar-cat-agent-skills-agent-consolidation-planner"
description: "Explore your agent inventory, review governance gaps, assess functional overlap, and discover line-of-business opportunities from supplied CSV exports."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_consolidation_planner", "rar_sha256": "cf563f9850727a8fd5a3b8504b224b3cfd15ef83dafe730c79a6ca6b22eedcef", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.5.6", "author": "Alex Clark", "tags": ["agent_inventory", "governance", "consolidation", "agent_discovery", "csv"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/agent_consolidation_planner`. The original RAPP
agent is preserved byte-for-byte in `agent_consolidation_planner_agent.py` and in the RCI capsule.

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
