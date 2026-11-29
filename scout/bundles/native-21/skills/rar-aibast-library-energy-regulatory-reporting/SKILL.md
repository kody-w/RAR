---
name: "rar-aibast-library-energy-regulatory-reporting"
description: "Review synthetic energy regulatory-report status, data-validation exceptions, submission tracking, and audit-readiness findings. Use for EPA, FERC, PHMSA, or state reporting preparation. The agent never files, certifies, signs, or transmits a report; an authorized regulatory owner must approve a source-backed package through future authenticated tools."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/energy_regulatory_reporting", "rar_sha256": "799c192ea31156c2b3a63c401e791e63b012005781b54ebaeadbc249c6abe2fa", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["regulatory", "reporting", "epa", "ferc", "audit", "compliance", "energy"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/energy_regulatory_reporting`. The original RAPP
agent is preserved byte-for-byte in `energy_regulatory_reporting_agent.py` and in the RCI capsule.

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

Regulatory Reporting Agent — Review synthetic energy regulatory-report status, data-validation exceptions, submission tracking, and audit-readiness findings. Use for EPA, FERC, PHMSA, or state reporting preparation. The agent never files, certifies, signs, or transmits a report; an authorized regulatory owner must approve a source-backed package through future authenticated tools.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/regulatory_reporting_stack/regulatory_reporting_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `energy_regulatory_reporting_agent.py` and embedded as the fenced Python below (sha256 799c192ea31156c2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `energy_regulatory_reporting_agent.py` first:

```bash
python3 energy_regulatory_reporting_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 energy_regulatory_reporting_agent.py   # or on stdin
python3 energy_regulatory_reporting_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/energy_regulatory_reporting_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/energy_regulatory_reporting_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/energy_regulatory_reporting/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Regulatory Reporting Agent — Review synthetic energy regulatory-report status, data-validation exceptions, submission tracking, and audit-readiness findings. Use for EPA, FERC, PHMSA, or state reporting preparation. The agent never files, certifies, signs, or transmits a report; an authorized regulatory owner must approve a source-backed package through future authenticated tools.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/regulatory_reporting_stack/regulatory_reporting_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/energy_regulatory_reporting',
    "version": '3.1.0',
    "display_name": 'Regulatory Reporting Agent',
    "description": 'Review synthetic energy regulatory-report status, data-validation exceptions, submission tracking, and audit-readiness findings. Use for EPA, FERC, PHMSA, or state reporting preparation. The agent never files, certifies, signs, or transmits a report; an authorized regulatory owner must approve a source-backed package through future authenticated tools.',
    "author": 'AIBAST',
    "tags": ['regulatory', 'reporting', 'epa', 'ferc', 'audit', 'compliance', 'energy'],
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
        "upstream_slug": 'energy-regulatory-reporting',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/regulatory_reporting_stack/regulatory_reporting_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'a66061dce7e9d66d',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/energy_stacks/regulatory_reporting_stack/regulatory_reporting_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.75, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:audit', 'tag:compliance', 'word:audit', 'word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class EnergyRegulatoryReporting(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'EnergyRegulatoryReporting'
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
    print(EnergyRegulatoryReporting().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
