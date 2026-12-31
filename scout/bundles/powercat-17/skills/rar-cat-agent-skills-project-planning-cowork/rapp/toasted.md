---
name: "rar-cat-agent-skills-project-planning-cowork"
description: "Points to \"Project Planning\" in \"CAT Agent Skills\" and doesn't do it itself: Turn project data into Gantt charts, risk matrices, PERT dependency networks, and RAID registers with a four-skill Cowork plugin."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/project_planning_cowork", "rar_sha256": "6cb5e9178364cc28beaa9c6e4285b6801d35c8230339acf4183ec1c34db0d645", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Andrew Hess", "tags": ["project_planning", "project_management", "gantt", "risk", "productivity"]}
---

Project Planning — Points to "Project Planning" in "CAT Agent Skills" and doesn't do it itself: Turn project data into Gantt charts, risk matrices, PERT dependency networks, and RAID registers with a four-skill Cowork plugin.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `project_planning_cowork_agent.py` and embedded as the fenced Python below (sha256 6cb5e9178364cc28…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `project_planning_cowork_agent.py` first:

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
Project Planning — Points to "Project Planning" in "CAT Agent Skills" and doesn't do it itself: Turn project data into Gantt charts, risk matrices, PERT dependency networks, and RAID registers with a four-skill Cowork plugin.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.2',
    "display_name": 'Project Planning',
    "description": 'Points to "Project Planning" in "CAT Agent Skills" and doesn\'t do it itself: Turn project data into Gantt charts, risk matrices, PERT dependency networks, and RAID registers with a four-skill Cowork plugin.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(ProjectPlanningCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
