---
name: "rar-aibast-library-fs-regulatory-compliance"
description: "Automates compliance monitoring and regulatory reporting to achieve proactive risk management with real-time surveillance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/fs_regulatory_compliance", "rar_sha256": "3de566807fe08395af2bec7b311fa5c809e2050ab8c126e93af10eca0ac1447a", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "4.1.0", "author": "AIBAST", "tags": ["compliance", "mifid_ii", "trade_surveillance", "best_execution", "transaction_reporting", "certifications", "financial_services"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/fs_regulatory_compliance`. The original RAPP
agent is preserved byte-for-byte in `fs_regulatory_compliance_agent.py` and in the RCI capsule.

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
