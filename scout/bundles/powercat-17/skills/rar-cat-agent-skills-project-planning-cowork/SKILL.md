---
name: "rar-cat-agent-skills-project-planning-cowork"
description: "Turn project data into Gantt charts, risk matrices, PERT dependency networks, and RAID registers with a four-skill Cowork plugin."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/project_planning_cowork", "rar_sha256": "5b5506988fb38b5e88e875636c5426f75a4cb19c864c1ef912041028bee74e10", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Andrew Hess", "tags": ["project_planning", "project_management", "gantt", "risk", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/project_planning_cowork`. The original RAPP
agent is preserved byte-for-byte in `project_planning_cowork_agent.py` and in the RCI capsule.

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

Project Planning — Turn project data into Gantt charts, risk matrices, PERT dependency networks, and RAID registers with a four-skill Cowork plugin.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/project-planning-cowork/
  Upstream author: Andrew Hess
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `project_planning_cowork_agent.py` and embedded as the fenced Python below (sha256 5b5506988fb38b5e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `project_planning_cowork_agent.py` first:

```bash
python3 project_planning_cowork_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 project_planning_cowork_agent.py   # or on stdin
python3 project_planning_cowork_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/project_planning_cowork_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/project_planning_cowork_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/project_planning_cowork/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Project Planning — Turn project data into Gantt charts, risk matrices, PERT dependency networks, and RAID registers with a four-skill Cowork plugin.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/project-planning-cowork/
  Upstream author: Andrew Hess
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/project_planning_cowork',
    "version": '3.0.1',
    "display_name": 'Project Planning',
    "description": 'Turn project data into Gantt charts, risk matrices, PERT dependency networks, and RAID registers with a four-skill Cowork plugin.',
    "author": 'Andrew Hess',
    "tags": ['project_planning', 'project_management', 'gantt', 'risk', 'productivity'],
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
        "upstream_slug": 'project-planning-cowork',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/project-planning-cowork/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '7d37eedbe4939c34',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.667, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:risk'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class ProjectPlanningCowork(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ProjectPlanningCowork'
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
    print(ProjectPlanningCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
