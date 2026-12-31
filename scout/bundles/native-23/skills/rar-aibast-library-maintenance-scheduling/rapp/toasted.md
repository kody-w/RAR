---
name: "rar-aibast-library-maintenance-scheduling"
description: "Points to \"Maintenance Scheduling Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Analyze a fixed synthetic maintenance snapshot and prepare review-ready alerts, schedule options, cost cases, draft work orders, calendars and optimization plans. Never control equipment, create or dispatch work orders, assign technicians, send notifications, or reserve parts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/maintenance_scheduling", "rar_sha256": "f180c568bd6a106795550c3450e61c5d40858d9ef8567fae11226f3035691bcb", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["maintenance", "predictive", "scheduling", "manufacturing", "iot"]}
---

Maintenance Scheduling Agent — Points to "Maintenance Scheduling Agent" in "AIBAST Agents Library" and doesn't do it itself: Analyze a fixed synthetic maintenance snapshot and prepare review-ready alerts, schedule options, cost cases, draft work orders, calendars and optimization plans. Never control equipment, create or dispatch work orders, assign technicians, send notifications, or reserve parts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/maintenance_scheduling_stack/maintenance_scheduling_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `maintenance_scheduling_agent.py` and embedded as the fenced Python below (sha256 f180c568bd6a1067…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `maintenance_scheduling_agent.py` first:

```bash
python3 maintenance_scheduling_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 maintenance_scheduling_agent.py   # or on stdin
python3 maintenance_scheduling_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/maintenance_scheduling_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/maintenance_scheduling_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/maintenance_scheduling/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Maintenance Scheduling Agent — Points to "Maintenance Scheduling Agent" in "AIBAST Agents Library" and doesn't do it itself: Analyze a fixed synthetic maintenance snapshot and prepare review-ready alerts, schedule options, cost cases, draft work orders, calendars and optimization plans. Never control equipment, create or dispatch work orders, assign technicians, send notifications, or reserve parts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/maintenance_scheduling_stack/maintenance_scheduling_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/maintenance_scheduling',
    "version": '3.0.1',
    "display_name": 'Maintenance Scheduling Agent',
    "description": 'Points to "Maintenance Scheduling Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Analyze a fixed synthetic maintenance snapshot and prepare review-ready alerts, schedule options, cost cases, draft work orders, calendars and optimization plans. Never control equipment, create or dispatch work orders, assign technicians, send notifications, or reserve parts.',
    "author": 'AIBAST',
    "tags": ['maintenance', 'predictive', 'scheduling', 'manufacturing', 'iot'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'maintenance-scheduling',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/maintenance_scheduling_stack/maintenance_scheduling_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '07218897b61b2421',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/manufacturing_stacks/maintenance_scheduling_stack/maintenance_scheduling_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.25, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class MaintenanceScheduling(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'MaintenanceScheduling'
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
    print(MaintenanceScheduling().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
