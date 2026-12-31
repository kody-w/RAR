---
name: "rar-aibast-library-fs-regulatory-compliance"
description: "Points to \"Regulatory Compliance Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Automates compliance monitoring and regulatory reporting to achieve proactive risk management with real-time surveillance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/fs_regulatory_compliance", "rar_sha256": "d164a96f696e626d89ba5393b993ab1afdcccadf2a6b907999dbfb1a9398a749", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "4.1.1", "author": "AIBAST", "tags": ["compliance", "mifid_ii", "trade_surveillance", "best_execution", "transaction_reporting", "certifications", "financial_services"]}
---

Regulatory Compliance Agent — Points to "Regulatory Compliance Agent" in "AIBAST Agents Library" and doesn't do it itself: Automates compliance monitoring and regulatory reporting to achieve proactive risk management with real-time surveillance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/regulatory_compliance_fs_stack/regulatory_compliance_fs_agent.py
  Upstream author: AIBAST
  Upstream version: 2.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `fs_regulatory_compliance_agent.py` and embedded as the fenced Python below (sha256 d164a96f696e626d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `fs_regulatory_compliance_agent.py` first:

```bash
python3 fs_regulatory_compliance_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 fs_regulatory_compliance_agent.py   # or on stdin
python3 fs_regulatory_compliance_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/fs_regulatory_compliance_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/fs_regulatory_compliance_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/fs_regulatory_compliance/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Regulatory Compliance Agent — Points to "Regulatory Compliance Agent" in "AIBAST Agents Library" and doesn't do it itself: Automates compliance monitoring and regulatory reporting to achieve proactive risk management with real-time surveillance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/regulatory_compliance_fs_stack/regulatory_compliance_fs_agent.py
  Upstream author: AIBAST
  Upstream version: 2.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/fs_regulatory_compliance',
    "version": '4.1.1',
    "display_name": 'Regulatory Compliance Agent',
    "description": 'Points to "Regulatory Compliance Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Automates compliance monitoring and regulatory reporting to achieve proactive risk management with real-time surveillance.',
    "author": 'AIBAST',
    "tags": ['compliance', 'mifid_ii', 'trade_surveillance', 'best_execution', 'transaction_reporting', 'certifications', 'financial_services'],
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
        "upstream_slug": 'fs-regulatory-compliance',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/regulatory_compliance_fs_stack/regulatory_compliance_fs_agent.py',
        "upstream_version": '2.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'cd41b89445ebd1ed',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/regulatory_compliance_fs_stack/regulatory_compliance_fs_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:compliance', 'word:compliance'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class FsRegulatoryCompliance(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FsRegulatoryCompliance'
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
    print(FsRegulatoryCompliance().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
