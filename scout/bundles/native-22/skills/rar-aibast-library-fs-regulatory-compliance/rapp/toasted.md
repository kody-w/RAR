---
name: "rar-aibast-library-fs-regulatory-compliance"
description: "Automates compliance monitoring and regulatory reporting to achieve proactive risk management with real-time surveillance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/fs_regulatory_compliance", "rar_sha256": "3de566807fe08395af2bec7b311fa5c809e2050ab8c126e93af10eca0ac1447a", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "4.1.0", "author": "AIBAST", "tags": ["compliance", "mifid_ii", "trade_surveillance", "best_execution", "transaction_reporting", "certifications", "financial_services"]}
---

Regulatory Compliance Agent — Automates compliance monitoring and regulatory reporting to achieve proactive risk management with real-time surveillance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `fs_regulatory_compliance_agent.py` and embedded as the fenced Python below (sha256 3de566807fe08395…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `fs_regulatory_compliance_agent.py` first:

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
Regulatory Compliance Agent — Automates compliance monitoring and regulatory reporting to achieve proactive risk management with real-time surveillance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '4.1.0',
    "display_name": 'Regulatory Compliance Agent',
    "description": 'Automates compliance monitoring and regulatory reporting to achieve proactive risk management with real-time surveillance.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(FsRegulatoryCompliance().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
