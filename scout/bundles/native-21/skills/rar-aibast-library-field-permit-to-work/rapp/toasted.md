---
name: "rar-aibast-library-field-permit-to-work"
description: "Points to \"Field Permit to Work Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Keep every field permit safe and on time: check the work request before a permit is raised, draft the risk assessment, check the isolation plan against the live switching state, record the control room's isolation confirmation with a crew notification draft, track sign-offs, crew briefings and permit acceptance, verify close-out, and show each permit's audit trail, so no crew starts work on an un\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/field_permit_to_work", "rar_sha256": "21de599ab19ddd1c19739b53b17a0110803f7a6d7b97d45aceeaa910e90b50a4", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["energy", "utilities", "permit_to_work", "field_safety", "isolation", "work_management"]}
---

Field Permit to Work Agent — Points to "Field Permit to Work Agent" in "AIBAST Agents Library" and doesn't do it itself: Keep every field permit safe and on time: check the work request before a permit is raised, draft the risk assessment, check the isolation plan against the live switching state, record the control room's isolation confirmation with a crew notification draft, track sign-offs, crew briefings and permit acceptance, verify close-out, and show each permit's audit trail, so no crew starts work on an un…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `field_permit_to_work_agent.py` and embedded as the fenced Python below (sha256 21de599ab19ddd1c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `field_permit_to_work_agent.py` first:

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
Field Permit to Work Agent — Points to "Field Permit to Work Agent" in "AIBAST Agents Library" and doesn't do it itself: Keep every field permit safe and on time: check the work request before a permit is raised, draft the risk assessment, check the isolation plan against the live switching state, record the control room's isolation confirmation with a crew notification draft, track sign-offs, crew briefings and permit acceptance, verify close-out, and show each permit's audit trail, so no crew starts work on an un…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.1.1',
    "display_name": 'Field Permit to Work Agent',
    "description": 'Points to "Field Permit to Work Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Keep every field permit safe and on time: check the work request before a permit is raised, draft the risk assessment, check the isolation plan against the live switching state, record the control room\'s isolation confirmation with a crew notification draft, track sign-offs, crew briefings and permit acceptance, verify close-out, and show each permit\'s audit trail, so no crew starts work on an un…',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(FieldPermitToWork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
