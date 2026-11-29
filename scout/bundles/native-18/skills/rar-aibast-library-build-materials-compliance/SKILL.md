---
name: "rar-aibast-library-build-materials-compliance"
description: "Keep grant-funded construction bills of materials compliant every week: flag items that newly fall out of the program's materials sourcing rule with cited evidence, find same-specification compliant alternates, watch vendor certificates, and keep the audit evidence package ready."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/build_materials_compliance", "rar_sha256": "4de09c39fca3786dc1f18da1588c5fefeeb4db96b978c1ef1b7e7d4cfb6ec915", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["manufacturing", "construction", "materials", "compliance", "procurement", "bill_of_materials"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/build_materials_compliance`. The original RAPP
agent is preserved byte-for-byte in `build_materials_compliance_agent.py` and in the RCI capsule.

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
