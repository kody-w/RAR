---
name: "rar-aibast-library-payments-operations"
description: "Help payments operations teams clear the daily release queue faster by validating payments against scheme rules, planning exception repairs, reviewing pre-release risk, reconciling settlement accounts, ordering the sanctions-alert review queue, watching correspondent limits and nostro funding, drafting customer verification for flagged payments, and answering status questions with evidence, while\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/payments_operations", "rar_sha256": "b868bf894b8c14ee44b67525fb2e9fe2904a446d9020f253b3ac700136ab8d7f", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["payments", "operations", "exceptions", "reconciliation", "financial_services"]}
---

Payments Operations Agent — Help payments operations teams clear the daily release queue faster by validating payments against scheme rules, planning exception repairs, reviewing pre-release risk, reconciling settlement accounts, ordering the sanctions-alert review queue, watching correspondent limits and nostro funding, drafting customer verification for flagged payments, and answering status questions with evidence, while…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/payments_operations_stack/payments_operations_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `payments_operations_agent.py` and embedded as the fenced Python below (sha256 b868bf894b8c14ee…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `payments_operations_agent.py` first:

```bash
python3 payments_operations_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 payments_operations_agent.py   # or on stdin
python3 payments_operations_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/payments_operations_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/payments_operations_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/payments_operations/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Payments Operations Agent — Help payments operations teams clear the daily release queue faster by validating payments against scheme rules, planning exception repairs, reviewing pre-release risk, reconciling settlement accounts, ordering the sanctions-alert review queue, watching correspondent limits and nostro funding, drafting customer verification for flagged payments, and answering status questions with evidence, while…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/payments_operations_stack/payments_operations_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/payments_operations',
    "version": '3.1.0',
    "display_name": 'Payments Operations Agent',
    "description": 'Help payments operations teams clear the daily release queue faster by validating payments against scheme rules, planning exception repairs, reviewing pre-release risk, reconciling settlement accounts, ordering the sanctions-alert review queue, watching correspondent limits and nostro funding, drafting customer verification for flagged payments, and answering status questions with evidence, while…',
    "author": 'AIBAST',
    "tags": ['payments', 'operations', 'exceptions', 'reconciliation', 'financial_services'],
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
        "upstream_slug": 'payments-operations',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/payments_operations_stack/payments_operations_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'ec5e9b4f3e2c583b',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/payments_operations_stack/payments_operations_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against', 'word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class PaymentsOperations(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PaymentsOperations'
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
    print(PaymentsOperations().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
