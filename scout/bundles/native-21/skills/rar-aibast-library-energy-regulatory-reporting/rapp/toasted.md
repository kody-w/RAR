---
name: "rar-aibast-library-energy-regulatory-reporting"
description: "Review synthetic energy regulatory-report status, data-validation exceptions, submission tracking, and audit-readiness findings. Use for EPA, FERC, PHMSA, or state reporting preparation. The agent never files, certifies, signs, or transmits a report; an authorized regulatory owner must approve a source-backed package through future authenticated tools."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/energy_regulatory_reporting", "rar_sha256": "799c192ea31156c2b3a63c401e791e63b012005781b54ebaeadbc249c6abe2fa", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["regulatory", "reporting", "epa", "ferc", "audit", "compliance", "energy"]}
---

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
