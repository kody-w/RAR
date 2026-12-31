---
name: "rar-aibast-library-build-materials-compliance"
description: "Points to \"Build Materials Compliance Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Keep grant-funded construction bills of materials compliant every week: flag items that newly fall out of the program's materials sourcing rule with cited evidence, find same-specification compliant alternates, watch vendor certificates, and keep the audit evidence package ready."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/build_materials_compliance", "rar_sha256": "8c2a1d6b9b24ced89c199581ca22db7599cb3545c5bb414400f4bc29dbd0c0f1", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["manufacturing", "construction", "materials", "compliance", "procurement", "bill_of_materials"]}
---

Build Materials Compliance Agent — Points to "Build Materials Compliance Agent" in "AIBAST Agents Library" and doesn't do it itself: Keep grant-funded construction bills of materials compliant every week: flag items that newly fall out of the program's materials sourcing rule with cited evidence, find same-specification compliant alternates, watch vendor certificates, and keep the audit evidence package ready.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/build_materials_compliance_stack/build_materials_compliance_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `build_materials_compliance_agent.py` and embedded as the fenced Python below (sha256 8c2a1d6b9b24ced8…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `build_materials_compliance_agent.py` first:

```bash
python3 build_materials_compliance_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 build_materials_compliance_agent.py   # or on stdin
python3 build_materials_compliance_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/build_materials_compliance_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/build_materials_compliance_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/build_materials_compliance/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Build Materials Compliance Agent — Points to "Build Materials Compliance Agent" in "AIBAST Agents Library" and doesn't do it itself: Keep grant-funded construction bills of materials compliant every week: flag items that newly fall out of the program's materials sourcing rule with cited evidence, find same-specification compliant alternates, watch vendor certificates, and keep the audit evidence package ready.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/build_materials_compliance_stack/build_materials_compliance_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/build_materials_compliance',
    "version": '3.0.1',
    "display_name": 'Build Materials Compliance Agent',
    "description": 'Points to "Build Materials Compliance Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Keep grant-funded construction bills of materials compliant every week: flag items that newly fall out of the program\'s materials sourcing rule with cited evidence, find same-specification compliant alternates, watch vendor certificates, and keep the audit evidence package ready.',
    "author": 'AIBAST',
    "tags": ['manufacturing', 'construction', 'materials', 'compliance', 'procurement', 'bill_of_materials'],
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
        "upstream_slug": 'build-materials-compliance',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/build_materials_compliance_stack/build_materials_compliance_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '5c328de333f9dec0',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/manufacturing_stacks/build_materials_compliance_stack/build_materials_compliance_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:compliance', 'word:audit', 'word:compliance'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class BuildMaterialsCompliance(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BuildMaterialsCompliance'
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
    print(BuildMaterialsCompliance().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
