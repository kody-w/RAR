---
name: "rar-aibast-library-payments-operations"
description: "Help payments operations teams clear the daily release queue faster by validating payments against scheme rules, planning exception repairs, reviewing pre-release risk, reconciling settlement accounts, ordering the sanctions-alert review queue, watching correspondent limits and nostro funding, drafting customer verification for flagged payments, and answering status questions with evidence, while\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/payments_operations", "rar_sha256": "b868bf894b8c14ee44b67525fb2e9fe2904a446d9020f253b3ac700136ab8d7f", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["payments", "operations", "exceptions", "reconciliation", "financial_services"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/payments_operations`. The original RAPP
agent is preserved byte-for-byte in `payments_operations_agent.py` and in the RCI capsule.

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
