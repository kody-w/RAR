---
name: "rar-aibast-library-maintenance-scheduling"
description: "Analyze a fixed synthetic maintenance snapshot and prepare review-ready alerts, schedule options, cost cases, draft work orders, calendars and optimization plans. Never control equipment, create or dispatch work orders, assign technicians, send notifications, or reserve parts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/maintenance_scheduling", "rar_sha256": "5d693b0dab3cfddc984425a48d6863040d4ff90d3d242125009bb8d09caa84ef", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["maintenance", "predictive", "scheduling", "manufacturing", "iot"]}
---

Maintenance Scheduling Agent — Analyze a fixed synthetic maintenance snapshot and prepare review-ready alerts, schedule options, cost cases, draft work orders, calendars and optimization plans. Never control equipment, create or dispatch work orders, assign technicians, send notifications, or reserve parts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `maintenance_scheduling_agent.py` and embedded as the fenced Python below (sha256 5d693b0dab3cfddc…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `maintenance_scheduling_agent.py` first:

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
Maintenance Scheduling Agent — Analyze a fixed synthetic maintenance snapshot and prepare review-ready alerts, schedule options, cost cases, draft work orders, calendars and optimization plans. Never control equipment, create or dispatch work orders, assign technicians, send notifications, or reserve parts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.0',
    "display_name": 'Maintenance Scheduling Agent',
    "description": 'Analyze a fixed synthetic maintenance snapshot and prepare review-ready alerts, schedule options, cost cases, draft work orders, calendars and optimization plans. Never control equipment, create or dispatch work orders, assign technicians, send notifications, or reserve parts.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(MaintenanceScheduling().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
