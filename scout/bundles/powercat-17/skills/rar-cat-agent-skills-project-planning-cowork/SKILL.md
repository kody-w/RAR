---
name: "rar-cat-agent-skills-project-planning-cowork"
description: "Turn project data into Gantt charts, risk matrices, PERT dependency networks, and RAID registers with a four-skill Cowork plugin."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/project_planning_cowork", "rar_sha256": "fda97432aa0e7429c9d2ad51296f40f984228907447ef92a9d48f29e87a9d73b", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.0", "author": "Andrew Hess", "tags": ["project_planning", "project_management", "gantt", "risk", "productivity"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#project-planning-cowork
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `project_planning_cowork_agent.py` and embedded as the fenced Python below (sha256 fda97432aa0e7429…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `project_planning_cowork_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#project-planning-cowork
  Upstream author: Andrew Hess
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/project_planning_cowork',
    "version": '3.0.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#project-planning-cowork',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'fc0d7c1a47191dac',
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
