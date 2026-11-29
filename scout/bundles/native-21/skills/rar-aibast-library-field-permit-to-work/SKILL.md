---
name: "rar-aibast-library-field-permit-to-work"
description: "Keep every field permit safe and on time: check the work request before a permit is raised, draft the risk assessment, check the isolation plan against the live switching state, record the control room's isolation confirmation with a crew notification draft, track sign-offs, crew briefings and permit acceptance, verify close-out, and show each permit's audit trail, so no crew starts work on an un\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/field_permit_to_work", "rar_sha256": "bfaf830675ac771133441d3937c71a74eff0ddb3aea2b6754c66d520eb84f76f", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["energy", "utilities", "permit_to_work", "field_safety", "isolation", "work_management"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/field_permit_to_work`. The original RAPP
agent is preserved byte-for-byte in `field_permit_to_work_agent.py` and in the RCI capsule.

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
