---
name: "rar-aibast-library-energy-regulatory-reporting"
description: "Points to \"Regulatory Reporting Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Review synthetic energy regulatory-report status, data-validation exceptions, submission tracking, and audit-readiness findings. Use for EPA, FERC, PHMSA, or state reporting preparation. The agent never files, certifies, signs, or transmits a report; an authorized regulatory owner must approve a source-backed package through future authenticated tools."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/energy_regulatory_reporting", "rar_sha256": "612b7105a31b765a42b2c8427712b6ae79a860e9fbe7759232085b3ff6883b72", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["regulatory", "reporting", "epa", "ferc", "audit", "compliance", "energy"]}
---

Regulatory Reporting Agent — Points to "Regulatory Reporting Agent" in "AIBAST Agents Library" and doesn't do it itself: Review synthetic energy regulatory-report status, data-validation exceptions, submission tracking, and audit-readiness findings. Use for EPA, FERC, PHMSA, or state reporting preparation. The agent never files, certifies, signs, or transmits a report; an authorized regulatory owner must approve a source-backed package through future authenticated tools.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `energy_regulatory_reporting_agent.py` and embedded as the fenced Python below (sha256 612b7105a31b765a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `energy_regulatory_reporting_agent.py` first:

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
Regulatory Reporting Agent — Points to "Regulatory Reporting Agent" in "AIBAST Agents Library" and doesn't do it itself: Review synthetic energy regulatory-report status, data-validation exceptions, submission tracking, and audit-readiness findings. Use for EPA, FERC, PHMSA, or state reporting preparation. The agent never files, certifies, signs, or transmits a report; an authorized regulatory owner must approve a source-backed package through future authenticated tools.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.1.1',
    "display_name": 'Regulatory Reporting Agent',
    "description": 'Points to "Regulatory Reporting Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Review synthetic energy regulatory-report status, data-validation exceptions, submission tracking, and audit-readiness findings. Use for EPA, FERC, PHMSA, or state reporting preparation. The agent never files, certifies, signs, or transmits a report; an authorized regulatory owner must approve a source-backed package through future authenticated tools.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(EnergyRegulatoryReporting().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
