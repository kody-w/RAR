---
name: "rar-aibast-library-reporting-package-validation"
description: "Points to \"Reporting Package Validation Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Validate a month-end reporting package before anyone builds the executive pack: file intake with source lineage, integrity checks that separate missing data from a reported zero, division variance against budget with explanation thresholds, driver bridge reconciliation, an owner-routed exception queue, and a draft executive summary. The agent is read-only; it never posts a journal, edits a submis\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/reporting_package_validation", "rar_sha256": "f7041441e493fb5e84ae9ab4a7b1669a59e78c3ff36e35a78c1afb1c11b7a048", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["finance", "fp_and_a", "month_end_close", "variance_analysis", "reporting_validation"]}
---

Reporting Package Validation Agent — Points to "Reporting Package Validation Agent" in "AIBAST Agents Library" and doesn't do it itself: Validate a month-end reporting package before anyone builds the executive pack: file intake with source lineage, integrity checks that separate missing data from a reported zero, division variance against budget with explanation thresholds, driver bridge reconciliation, an owner-routed exception queue, and a draft executive summary. The agent is read-only; it never posts a journal, edits a submis…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/reporting_package_validation_stack/reporting_package_validation_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `reporting_package_validation_agent.py` and embedded as the fenced Python below (sha256 f7041441e493fb5e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `reporting_package_validation_agent.py` first:

```bash
python3 reporting_package_validation_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 reporting_package_validation_agent.py   # or on stdin
python3 reporting_package_validation_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/reporting_package_validation_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/reporting_package_validation_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/reporting_package_validation/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Reporting Package Validation Agent — Points to "Reporting Package Validation Agent" in "AIBAST Agents Library" and doesn't do it itself: Validate a month-end reporting package before anyone builds the executive pack: file intake with source lineage, integrity checks that separate missing data from a reported zero, division variance against budget with explanation thresholds, driver bridge reconciliation, an owner-routed exception queue, and a draft executive summary. The agent is read-only; it never posts a journal, edits a submis…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/reporting_package_validation_stack/reporting_package_validation_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/reporting_package_validation',
    "version": '3.0.1',
    "display_name": 'Reporting Package Validation Agent',
    "description": 'Points to "Reporting Package Validation Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Validate a month-end reporting package before anyone builds the executive pack: file intake with source lineage, integrity checks that separate missing data from a reported zero, division variance against budget with explanation thresholds, driver bridge reconciliation, an owner-routed exception queue, and a draft executive summary. The agent is read-only; it never posts a journal, edits a submis…',
    "author": 'AIBAST',
    "tags": ['finance', 'fp_and_a', 'month_end_close', 'variance_analysis', 'reporting_validation'],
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
        "upstream_slug": 'reporting-package-validation',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/reporting_package_validation_stack/reporting_package_validation_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'acf16edec9f02585',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/reporting_package_validation_stack/reporting_package_validation_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.667, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against', 'word:validate'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class ReportingPackageValidation(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ReportingPackageValidation'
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
    print(ReportingPackageValidation().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
