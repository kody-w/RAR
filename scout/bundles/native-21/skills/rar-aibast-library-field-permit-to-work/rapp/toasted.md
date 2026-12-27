---
name: "rar-aibast-library-field-permit-to-work"
description: "Keep every field permit safe and on time: check the work request before a permit is raised, draft the risk assessment, check the isolation plan against the live switching state, record the control room's isolation confirmation with a crew notification draft, track sign-offs, crew briefings and permit acceptance, verify close-out, and show each permit's audit trail, so no crew starts work on an un\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/field_permit_to_work", "rar_sha256": "bfaf830675ac771133441d3937c71a74eff0ddb3aea2b6754c66d520eb84f76f", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["energy", "utilities", "permit_to_work", "field_safety", "isolation", "work_management"]}
---

Field Permit to Work Agent — Keep every field permit safe and on time: check the work request before a permit is raised, draft the risk assessment, check the isolation plan against the live switching state, record the control room's isolation confirmation with a crew notification draft, track sign-offs, crew briefings and permit acceptance, verify close-out, and show each permit's audit trail, so no crew starts work on an un…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/field_permit_to_work_stack/field_permit_to_work_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `field_permit_to_work_agent.py` and embedded as the fenced Python below (sha256 bfaf830675ac7711…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `field_permit_to_work_agent.py` first:

```bash
python3 field_permit_to_work_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 field_permit_to_work_agent.py   # or on stdin
python3 field_permit_to_work_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/field_permit_to_work_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/field_permit_to_work_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/field_permit_to_work/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Field Permit to Work Agent — Keep every field permit safe and on time: check the work request before a permit is raised, draft the risk assessment, check the isolation plan against the live switching state, record the control room's isolation confirmation with a crew notification draft, track sign-offs, crew briefings and permit acceptance, verify close-out, and show each permit's audit trail, so no crew starts work on an un…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/field_permit_to_work_stack/field_permit_to_work_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/field_permit_to_work',
    "version": '3.1.0',
    "display_name": 'Field Permit to Work Agent',
    "description": "Keep every field permit safe and on time: check the work request before a permit is raised, draft the risk assessment, check the isolation plan against the live switching state, record the control room's isolation confirmation with a crew notification draft, track sign-offs, crew briefings and permit acceptance, verify close-out, and show each permit's audit trail, so no crew starts work on an un…",
    "author": 'AIBAST',
    "tags": ['energy', 'utilities', 'permit_to_work', 'field_safety', 'isolation', 'work_management'],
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
        "upstream_slug": 'field-permit-to-work',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/field_permit_to_work_stack/field_permit_to_work_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '017a966f28d5e6a1',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/energy_stacks/field_permit_to_work_stack/field_permit_to_work_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.667, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against', 'word:audit', 'word:check', 'word:verify'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class FieldPermitToWork(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FieldPermitToWork'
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
    print(FieldPermitToWork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
