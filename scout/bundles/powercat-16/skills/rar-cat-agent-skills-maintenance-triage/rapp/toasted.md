---
name: "rar-cat-agent-skills-maintenance-triage"
description: "Move a fault forward: read the fault note, alarm codes and asset history, rank the likely failure modes against OEM manuals and past work orders, prioritise by asset criticality and downtime cost, and draft the work-order update with a recommended action."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/maintenance_triage", "rar_sha256": "4b6313c5d9be6efce6fbd9b06aa83049c651ab48141bab8a464b45c767831bf6", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.3.2", "author": "Microsoft", "tags": ["maintenance", "triage", "cmms", "reliability", "failure_mode", "work_order"]}
---

Maintenance Triage — Move a fault forward: read the fault note, alarm codes and asset history, rank the likely failure modes against OEM manuals and past work orders, prioritise by asset criticality and downtime cost, and draft the work-order update with a recommended action.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/maintenance-triage/
  Upstream author: Microsoft
  Upstream version: 1.3.1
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `maintenance_triage_agent.py` and embedded as the fenced Python below (sha256 4b6313c5d9be6efc…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `maintenance_triage_agent.py` first:

```bash
python3 maintenance_triage_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 maintenance_triage_agent.py   # or on stdin
python3 maintenance_triage_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/maintenance_triage_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/maintenance_triage_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/maintenance_triage/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Maintenance Triage — Move a fault forward: read the fault note, alarm codes and asset history, rank the likely failure modes against OEM manuals and past work orders, prioritise by asset criticality and downtime cost, and draft the work-order update with a recommended action.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/maintenance-triage/
  Upstream author: Microsoft
  Upstream version: 1.3.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/maintenance_triage',
    "version": '3.3.2',
    "display_name": 'Maintenance Triage',
    "description": 'Move a fault forward: read the fault note, alarm codes and asset history, rank the likely failure modes against OEM manuals and past work orders, prioritise by asset criticality and downtime cost, and draft the work-order update with a recommended action.',
    "author": 'Microsoft',
    "tags": ['maintenance', 'triage', 'cmms', 'reliability', 'failure_mode', 'work_order'],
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
        "upstream_slug": 'maintenance-triage',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/maintenance-triage/',
        "upstream_version": '1.3.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '4eac5757a9521973',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.333, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class MaintenanceTriage(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'MaintenanceTriage'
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
    print(MaintenanceTriage().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
