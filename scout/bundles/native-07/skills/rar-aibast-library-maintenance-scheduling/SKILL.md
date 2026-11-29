---
name: "rar-aibast-library-maintenance-scheduling"
description: "Analyze a fixed synthetic maintenance snapshot and prepare review-ready alerts, schedule options, cost cases, draft work orders, calendars and optimization plans. Never control equipment, create or dispatch work orders, assign technicians, send notifications, or reserve parts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/maintenance_scheduling", "rar_sha256": "5d693b0dab3cfddc984425a48d6863040d4ff90d3d242125009bb8d09caa84ef", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["maintenance", "predictive", "scheduling", "manufacturing", "iot"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/maintenance_scheduling`. The original RAPP
agent is preserved byte-for-byte in `maintenance_scheduling_agent.py` and in the RCI capsule.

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
