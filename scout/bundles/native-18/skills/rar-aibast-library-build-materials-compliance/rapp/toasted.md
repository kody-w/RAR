---
name: "rar-aibast-library-build-materials-compliance"
description: "Keep grant-funded construction bills of materials compliant every week: flag items that newly fall out of the program's materials sourcing rule with cited evidence, find same-specification compliant alternates, watch vendor certificates, and keep the audit evidence package ready."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/build_materials_compliance", "rar_sha256": "4de09c39fca3786dc1f18da1588c5fefeeb4db96b978c1ef1b7e7d4cfb6ec915", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["manufacturing", "construction", "materials", "compliance", "procurement", "bill_of_materials"]}
---

Build Materials Compliance Agent — Keep grant-funded construction bills of materials compliant every week: flag items that newly fall out of the program's materials sourcing rule with cited evidence, find same-specification compliant alternates, watch vendor certificates, and keep the audit evidence package ready.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `build_materials_compliance_agent.py` and embedded as the fenced Python below (sha256 4de09c39fca3786d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `build_materials_compliance_agent.py` first:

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
Build Materials Compliance Agent — Keep grant-funded construction bills of materials compliant every week: flag items that newly fall out of the program's materials sourcing rule with cited evidence, find same-specification compliant alternates, watch vendor certificates, and keep the audit evidence package ready.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.0',
    "display_name": 'Build Materials Compliance Agent',
    "description": "Keep grant-funded construction bills of materials compliant every week: flag items that newly fall out of the program's materials sourcing rule with cited evidence, find same-specification compliant alternates, watch vendor certificates, and keep the audit evidence package ready.",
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(BuildMaterialsCompliance().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
