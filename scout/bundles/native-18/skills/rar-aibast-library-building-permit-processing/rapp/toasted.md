---
name: "rar-aibast-library-building-permit-processing"
description: "Automate building permit review processes to enable faster service, lower operational costs, and higher citizen satisfaction."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/building_permit_processing", "rar_sha256": "0d8442f7a2046f7ea846917b9f058e25e1acaf0da3cfd8c4694491fca8a89686", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["permits", "building", "zoning", "inspection", "local_government", "fees"]}
---

Building Permit Processing Agent — Automate building permit review processes to enable faster service, lower operational costs, and higher citizen satisfaction.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/building_permit_processing_stack/building_permit_processing_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `building_permit_processing_agent.py` and embedded as the fenced Python below (sha256 0d8442f7a2046f7e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `building_permit_processing_agent.py` first:

```bash
python3 building_permit_processing_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 building_permit_processing_agent.py   # or on stdin
python3 building_permit_processing_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/building_permit_processing_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/building_permit_processing_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/building_permit_processing/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Building Permit Processing Agent — Automate building permit review processes to enable faster service, lower operational costs, and higher citizen satisfaction.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/building_permit_processing_stack/building_permit_processing_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/building_permit_processing',
    "version": '3.1.0',
    "display_name": 'Building Permit Processing Agent',
    "description": 'Automate building permit review processes to enable faster service, lower operational costs, and higher citizen satisfaction.',
    "author": 'AIBAST',
    "tags": ['permits', 'building', 'zoning', 'inspection', 'local_government', 'fees'],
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
        "upstream_slug": 'building-permit-processing',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/building_permit_processing_stack/building_permit_processing_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'b235903bfff0bfd4',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/slg_government_stacks/building_permit_processing_stack/building_permit_processing_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class BuildingPermitProcessing(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BuildingPermitProcessing'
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
    print(BuildingPermitProcessing().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
