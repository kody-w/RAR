---
name: "rar-cat-agent-skills-project-planning-cowork"
description: "Turn project data into Gantt charts, risk matrices, PERT dependency networks, and RAID registers with a four-skill Cowork plugin."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/project_planning_cowork", "rar_sha256": "5b5506988fb38b5e88e875636c5426f75a4cb19c864c1ef912041028bee74e10", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Andrew Hess", "tags": ["project_planning", "project_management", "gantt", "risk", "productivity"]}
---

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
