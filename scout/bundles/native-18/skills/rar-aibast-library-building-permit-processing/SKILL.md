---
name: "rar-aibast-library-building-permit-processing"
description: "Automate building permit review processes to enable faster service, lower operational costs, and higher citizen satisfaction."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/building_permit_processing", "rar_sha256": "0d8442f7a2046f7ea846917b9f058e25e1acaf0da3cfd8c4694491fca8a89686", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["permits", "building", "zoning", "inspection", "local_government", "fees"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/building_permit_processing`. The original RAPP
agent is preserved byte-for-byte in `building_permit_processing_agent.py` and in the RCI capsule.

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
